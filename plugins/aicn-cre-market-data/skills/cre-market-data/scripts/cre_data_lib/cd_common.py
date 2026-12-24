"""Shared HTTP, figure and error helpers. Standard library only, Python 3.8+.

Rules baked in here, not left to each fetcher:
  * Only hosts on ALLOWED_HOSTS are ever contacted.
  * Every request has a timeout. Transient failures are retried a bounded number of times.
  * Keys are read by the caller from environment variables and are stripped from every URL
    this module returns, prints or stores. Nothing is written to disk.
  * A figure that cannot be sourced is None with a reason. It is never zero and never estimated.
"""
import datetime
import json
import os
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request

VERSION = "1.0.0"
DEFAULT_UA = "cre-agent-skills-public-data/%s (+https://github.com/ahacker-1/cre-agent-skills)" % VERSION

ALLOWED_HOSTS = frozenset([
    "geocoding.geo.census.gov",   # Census Geocoder (keyless)
    "api.census.gov",             # Census Data API, ACS (key required)
    "www2.census.gov",            # Census Building Permits Survey files (keyless)
    "api.bls.gov",                # BLS Public Data API (v1 keyless, v2 key)
    "hazards.fema.gov",           # FEMA National Flood Hazard Layer (keyless)
    "services.arcgis.com",        # HUD Fair Market Rents feature layer (keyless)
    "www.huduser.gov",            # HUD USER API (token required)
    "home.treasury.gov",          # Treasury par yield curve (keyless)
    "markets.newyorkfed.org",     # New York Fed SOFR (keyless)
    "api.stlouisfed.org",         # FRED (key required)
    "data.sec.gov",               # SEC EDGAR APIs (keyless, declared User-Agent)
    "www.sec.gov",                # SEC ticker to CIK file (keyless, declared User-Agent)
])

SECRET_PARAMS = frozenset(["key", "api_key", "apikey", "registrationkey", "token"])


class FetchError(Exception):
    """kind is one of: host_blocked, network, timeout, http, parse, api, no_match, no_data."""

    def __init__(self, kind, message, status=None, url=None):
        Exception.__init__(self, message)
        self.kind = kind
        self.message = message
        self.status = status
        self.url = url

    def as_dict(self):
        d = {"kind": self.kind, "message": self.message}
        if self.status is not None:
            d["http_status"] = self.status
        return d


class Response(object):
    def __init__(self, status, body, url, headers, retrieved_at):
        self.status = status
        self.body = body
        self.url = url
        self.headers = headers
        self.retrieved_at = retrieved_at

    def text(self):
        return self.body.decode("utf-8", "replace")

    def json(self):
        try:
            return json.loads(self.body.decode("utf-8", "replace"))
        except ValueError:
            hint = ""
            if "missing_key" in (self.url or ""):
                hint = " The service redirected to its missing-key page: a key is required."
            raise FetchError("parse", "Response was not valid JSON." + hint, self.status, redact_url(self.url))


def utc_now():
    return datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z"


def _env_float(name, default):
    try:
        return float(os.environ.get(name, default))
    except ValueError:
        return float(default)


def redact_url(url):
    """Remove secret query parameters so a key can never reach output."""
    if not url:
        return url
    parts = urllib.parse.urlsplit(url)
    if not parts.query:
        return url
    kept = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
            if k.lower() not in SECRET_PARAMS]
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, parts.path,
                                    urllib.parse.urlencode(kept), parts.fragment))


def redact_text(text, secrets=()):
    for s in secrets:
        if s:
            text = text.replace(s, "[redacted]")
    return text


_last_call = {}


class _GuardedRedirect(urllib.request.HTTPRedirectHandler):
    """Re-applies the allowlist and https-only rule to every redirect target.

    The stock handler follows a redirect to any host or scheme and forwards the Authorization
    header with it. This one refuses a target that is not https on an allowed host, and drops
    Authorization if the redirect moves to a different host.
    """

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parts = urllib.parse.urlsplit(newurl)
        if parts.scheme != "https" or (parts.hostname or "") not in ALLOWED_HOSTS:
            raise FetchError("host_blocked", "Redirect to %s refused: not https on an allowed host." %
                             (parts.hostname or "an unknown host"), url=redact_url(newurl))
        new = urllib.request.HTTPRedirectHandler.redirect_request(self, req, fp, code, msg, headers, newurl)
        if new is not None and parts.hostname != (urllib.parse.urlsplit(req.full_url).hostname or ""):
            new.remove_header("Authorization")
        return new


_OPENER = urllib.request.build_opener(_GuardedRedirect)


def http_get(url, params=None, headers=None, ua=None, timeout=None, retries=None,
             min_interval=0.0, json_body=None, bearer=None, ok_statuses=(), secrets=()):
    """GET (or POST when json_body is given). Returns Response. Raises FetchError.

    ok_statuses: extra HTTP statuses to return instead of raising (for example 404).
    secrets: strings (keys) scrubbed from any error message.
    """
    if params:
        url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
    split = urllib.parse.urlsplit(url)
    host = split.hostname or ""
    shown = redact_url(url)
    if split.scheme != "https":
        raise FetchError("host_blocked", "Only https URLs are fetched.", url=shown)
    if host not in ALLOWED_HOSTS:
        raise FetchError("host_blocked", "Host %s is not on this tool's allowlist." % host, url=shown)
    timeout = timeout if timeout is not None else _env_float("CRE_DATA_TIMEOUT", 20)
    retries = int(retries if retries is not None else _env_float("CRE_DATA_RETRIES", 2))
    base_sleep = _env_float("CRE_DATA_RETRY_SLEEP", 1.0)
    hdrs = {"User-Agent": ua or DEFAULT_UA, "Accept": "application/json, */*;q=0.5"}
    if headers:
        hdrs.update(headers)
    if bearer:
        hdrs["Authorization"] = "Bearer " + bearer
    data = None
    if json_body is not None:
        data = json.dumps(json_body).encode("utf-8")
        hdrs["Content-Type"] = "application/json"
    last = None
    for attempt in range(retries + 1):
        if min_interval:
            wait = min_interval - (time.time() - _last_call.get(host, 0))
            if wait > 0:
                time.sleep(wait)
        _last_call[host] = time.time()
        req = urllib.request.Request(url, data=data, headers=hdrs)
        try:
            r = _OPENER.open(req, timeout=timeout)
            body = r.read()
            return Response(r.status, body, r.geturl(), dict(r.headers.items()), utc_now())
        except urllib.error.HTTPError as e:
            status = e.code
            if status in ok_statuses:
                return Response(status, e.read() or b"", e.geturl(), dict(e.headers.items()), utc_now())
            retry_after = 0.0
            try:
                retry_after = min(5.0, float(e.headers.get("Retry-After", 0)))
            except (TypeError, ValueError):
                pass
            last = FetchError("http", "HTTP %d from %s" % (status, host), status, shown)
            if status in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(max(retry_after, base_sleep * (attempt + 1)))
                continue
            raise last
        except (socket.timeout, TimeoutError):
            last = FetchError("timeout", "Timed out after %ss waiting for %s" % (timeout, host), None, shown)
        except urllib.error.URLError as e:
            reason = e.reason
            if isinstance(reason, (socket.timeout, TimeoutError)):
                last = FetchError("timeout", "Timed out after %ss waiting for %s" % (timeout, host), None, shown)
            else:
                last = FetchError("network", redact_text("Could not reach %s: %s" % (host, reason), secrets), None, shown)
        except (ConnectionError, OSError) as e:
            last = FetchError("network", redact_text("Connection to %s failed: %s" % (host, e), secrets), None, shown)
        if attempt < retries:
            time.sleep(base_sleep * (attempt + 1))
    raise last


def fig(value, source, url, geography, period, unit=None, retrieved_at=None, reason=None, note=None, **extra):
    """One figure. Every figure carries source, URL, geography, period and retrieval time.

    value None requires a reason. Zero is only ever a reported zero.
    """
    if value is None and not reason:
        raise ValueError("A null figure needs a reason.")
    d = {"value": value}
    if unit:
        d["unit"] = unit
    d.update({"source": source, "url": redact_url(url), "geography": geography,
              "period": period, "retrieved_at": retrieved_at or utc_now()})
    if value is None:
        d["reason"] = reason
    if note:
        d["note"] = note
    d.update(extra)
    return d


def null_fig(reason, source, url, geography, period=None, unit=None, retrieved_at=None):
    return fig(None, source, url, geography, period, unit=unit, retrieved_at=retrieved_at, reason=reason)


def to_number(text):
    """Parse a numeric string. Returns None for blanks, dashes and sentinels."""
    if text is None:
        return None
    if isinstance(text, (int, float)):
        return text
    t = str(text).strip().replace(",", "")
    if t in ("", "-", ".", "NA", "N/A", "(NA)", "null"):
        return None
    try:
        f = float(t)
    except ValueError:
        return None
    return int(f) if f == int(f) and "." not in t else f


def new_output(command, inputs):
    return {
        "tool": "cre_data", "tool_version": VERSION, "command": command,
        "generated_at": utc_now(), "inputs": inputs,
        "sections": {}, "errors": [], "notices": [],
    }


def add_error(out, section, err):
    e = {"section": section}
    if isinstance(err, FetchError):
        e.update(err.as_dict())
        if err.url:
            e["url"] = err.url
    else:
        e.update({"kind": "internal", "message": str(err)})
    out["errors"].append(e)


def skipped(reason, how_to_enable=None):
    d = {"status": "skipped", "reason": reason}
    if how_to_enable:
        d["how_to_enable"] = how_to_enable
    return d


def env_secret(name):
    """Read a key from the environment. Never print, log or store the return value."""
    v = os.environ.get(name, "").strip()
    return v or None


def ms_to_date(ms):
    """ArcGIS epoch milliseconds to ISO date. Sentinel far-future dates become None."""
    if ms is None:
        return None
    try:
        d = datetime.datetime.utcfromtimestamp(ms / 1000.0)
    except (OverflowError, OSError, ValueError):
        return None
    if d.year >= 9000 or d.year < 1900:
        return None
    return d.date().isoformat()


def fips_ok(value, width):
    return bool(value) and re.fullmatch(r"\d{%d}" % width, str(value)) is not None
