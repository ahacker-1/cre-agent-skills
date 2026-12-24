"""Census Geocoder: address or point to coordinates and Census geography. Keyless."""
import re

from cd_common import FetchError, http_get, redact_url

BASE = "https://geocoding.geo.census.gov/geocoder/geographies/"
DOCS = "https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html"
SOURCE = "U.S. Census Bureau Geocoder (Public_AR_Current benchmark, Current_Current vintage)"


def _first(geos, key):
    items = geos.get(key) or []
    return items[0] if items else {}


def _location(match_or_geos, coords, matched, resp, query_type):
    geos = match_or_geos
    state = _first(geos, "States")
    county = _first(geos, "Counties")
    tract = _first(geos, "Census Tracts")
    place = _first(geos, "Incorporated Places")
    csa = _first(geos, "Combined Statistical Areas")
    loc = {
        "matched_address": matched,
        "latitude": coords.get("y"), "longitude": coords.get("x"),
        "state_fips": state.get("STATE") or state.get("GEOID"),
        "state_abbr": state.get("STUSAB"),
        "county_fips": county.get("COUNTY"),
        "county_geoid": county.get("GEOID"),
        "county_name": county.get("NAME"),
        "tract_geoid": tract.get("GEOID"),
        "tract_name": tract.get("NAME"),
        "place_name": place.get("NAME"),
        "csa_name": csa.get("NAME"),
        "source": SOURCE, "url": redact_url(resp.url), "docs": DOCS,
        "retrieved_at": resp.retrieved_at, "query_type": query_type,
        "warnings": [],
    }
    loc["warnings"].append(
        "Coordinates are interpolated along the street address range, not surveyed to the parcel. "
        "Confirm the point sits on the right parcel before relying on a point-based result.")
    return loc


def geocode_address(address):
    """Return (location dict | None, reason | None). Raises FetchError on outage."""
    if not address or not address.strip():
        return None, "No address was given."
    resp = http_get(BASE + "onelineaddress", params={
        "address": address.strip(), "benchmark": "Public_AR_Current",
        "vintage": "Current_Current", "format": "json"})
    data = resp.json()
    result = data.get("result") or {}
    matches = result.get("addressMatches") or []
    if not matches:
        return None, ("The Census Geocoder found no match. It needs a structure number and street name, "
                      "works best with city and state or ZIP, and does not match PO boxes, intersections "
                      "or building names. Check the spelling, or pass --lat and --lon instead.")
    m = matches[0]
    loc = _location(m.get("geographies") or {}, m.get("coordinates") or {}, m.get("matchedAddress"), resp, "address")
    if len(matches) > 1:
        loc["warnings"].append("%d address matches returned; the first was used. Check matched_address." % len(matches))
    want = re.match(r"\s*(\d+)", address)
    got = re.match(r"\s*(\d+)", m.get("matchedAddress") or "")
    if want and got and want.group(1) != got.group(1):
        loc["warnings"].append("House number differs from the input (%s vs %s). The match may be a nearby address."
                               % (want.group(1), got.group(1)))
    if not loc["county_fips"] or not loc["state_fips"]:
        return None, "The geocoder matched the address but returned no county. Treat the match as unusable."
    return loc, None


def locate_point(lat, lon):
    """Resolve geography for a latitude and longitude."""
    resp = http_get(BASE + "coordinates", params={
        "x": repr(float(lon)), "y": repr(float(lat)), "benchmark": "Public_AR_Current",
        "vintage": "Current_Current", "format": "json"})
    geos = (resp.json().get("result") or {}).get("geographies") or {}
    if not geos or not (geos.get("Counties") or []):
        return None, "No U.S. Census geography was found at that point (outside the United States, or in open water)."
    loc = _location(geos, {"x": float(lon), "y": float(lat)}, None, resp, "coordinates")
    loc["warnings"] = ["Coordinates were supplied by the user, not geocoded."]
    return loc, None
