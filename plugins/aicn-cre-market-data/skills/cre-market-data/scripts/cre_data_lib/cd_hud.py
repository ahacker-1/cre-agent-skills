"""HUD Fair Market Rents. Keyless path: HUD's public ArcGIS layer. Optional: HUD USER API (token required)."""
from cd_common import FetchError, env_secret, fig, http_get, null_fig, to_number

LAYER = "https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/Fair_Market_Rents/FeatureServer/0"
SOURCE = "HUD Fair Market Rents (HUD open data feature layer)"
DOCS = "https://www.huduser.gov/portal/datasets/fmr.html"
VINTAGE_NOTE = ("The layer carries no fiscal-year field, so the FMR year is not verified by this tool. "
                "Confirm the fiscal year at huduser.gov/portal/datasets/fmr.html before quoting a figure.")
BEDS = [("studio", "FMR_0BDR"), ("1br", "FMR_1BDR"), ("2br", "FMR_2BDR"), ("3br", "FMR_3BDR"), ("4br", "FMR_4BDR")]
API = "https://www.huduser.gov/hudapi/public"
HOW_TO_TOKEN = ("The HUD USER API needs a free account and token (huduser.gov/portal/dataset/fmr-api.html); "
                "set HUD_API_TOKEN. Not required for the metro-level rents above.")


def fmr_at_point(lat, lon):
    geo = "FMR area containing point %.6f, %.6f" % (lat, lon)
    params = {"geometry": "%s,%s" % (repr(float(lon)), repr(float(lat))), "geometryType": "esriGeometryPoint",
              "inSR": "4326", "spatialRel": "esriSpatialRelIntersects",
              "outFields": "FMR_CODE,FMR_AREANAME,FMR_0BDR,FMR_1BDR,FMR_2BDR,FMR_3BDR,FMR_4BDR",
              "returnGeometry": "false", "f": "json"}
    resp = http_get(LAYER + "/query", params=params, retries=3)
    data = resp.json()
    if "error" in data:
        raise FetchError("api", "HUD layer error: %s" % data["error"].get("message"), resp.status, LAYER)
    feats = data.get("features") or []
    out = {}
    if not feats:
        for name, _ in BEDS:
            out["fmr_" + name] = null_fig("No FMR area contains this point (outside U.S. FMR coverage).",
                                          SOURCE, LAYER, geo, None, "USD per month", resp.retrieved_at)
        return out
    a = feats[0]["attributes"]
    area = a.get("FMR_AREANAME")
    for name, field in BEDS:
        v = to_number(a.get(field))
        if v is None or v <= 0:
            out["fmr_" + name] = null_fig("HUD published no %s rent for this area." % name, SOURCE, LAYER,
                                          area or geo, None, "USD per month", resp.retrieved_at)
        else:
            out["fmr_" + name] = fig(v, SOURCE, LAYER, area or geo, None, "USD per month gross rent (rent plus utilities)",
                                     resp.retrieved_at, fmr_code=a.get("FMR_CODE"),
                                     period_unverified=VINTAGE_NOTE)
    return out


def api_county(state_fips, county_fips):
    """Optional HUD USER API pull (FMR and income limits). Needs HUD_API_TOKEN. Not live-tested."""
    token = env_secret("HUD_API_TOKEN")
    if not token:
        raise FetchError("api", "HUD_API_TOKEN is not set. " + HOW_TO_TOKEN)
    entity = "%s%s99999" % (state_fips, county_fips)
    out = {}
    for label, path in (("fmr", "fmr/data/"), ("income_limits", "il/data/")):
        url = "%s/%s%s" % (API, path, entity)
        resp = http_get(url, bearer=token, secrets=(token,))
        d = resp.json()
        body = d.get("data") if isinstance(d, dict) else None
        if not body:
            out[label] = null_fig("HUD API returned no data for entity %s." % entity, "HUD USER API", url, entity, retrieved_at=resp.retrieved_at)
        else:
            out[label] = fig(body, "HUD USER API", url, entity, str(body.get("year")) if isinstance(body, dict) and body.get("year") else None,
                             "as returned by HUD", resp.retrieved_at,
                             note="Passed through as returned. This path was not live-tested in this repo (token required).")
    return out
