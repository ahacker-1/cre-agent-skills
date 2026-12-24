"""FEMA National Flood Hazard Layer (NFHL) point query. Keyless ArcGIS REST service."""
from cd_common import FetchError, fig, http_get, ms_to_date, null_fig, to_number

BASE = "https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer"
DOCS = "https://www.fema.gov/flood-maps/national-flood-hazard-layer"
SOURCE = "FEMA National Flood Hazard Layer (current effective data)"
SENTINEL = -9999
ZONE_FIELDS = "FLD_ZONE,ZONE_SUBTY,SFHA_TF,STATIC_BFE,V_DATUM,DEPTH,DFIRM_ID"
PANEL_FIELDS = "DFIRM_ID,FIRM_PAN,PANEL_TYP,EFF_DATE"
JURIS_FIELDS = "POL_NAME1,CID,CO_FIPS,ST_FIPS"
BUFFER_METERS = 60
HOW_TO = ("No-code route: open the FEMA Map Service Center (msc.fema.gov/portal), enter the address, and "
          "download the FIRMette. For an official determination use a licensed flood zone determination.")


def _query(layer, lon, lat, out_fields, distance=None):
    """One layer query. The FEMA service intermittently answers 400 or resets the connection for a valid
    request, so those are retried a few times before the layer is reported as unavailable."""
    import os
    import time
    params = {"geometry": "%s,%s" % (repr(float(lon)), repr(float(lat))),
              "geometryType": "esriGeometryPoint", "inSR": "4326",
              "spatialRel": "esriSpatialRelIntersects", "outFields": out_fields,
              "returnGeometry": "false", "f": "json"}
    if distance:
        params["distance"] = str(distance)
        params["units"] = "esriSRUnit_Meter"
    url = "%s/%d/query" % (BASE, layer)
    try:
        pause = float(os.environ.get("CRE_DATA_RETRY_SLEEP", "1.0"))
    except ValueError:
        pause = 1.0
    last = None
    for attempt in range(4):
        try:
            resp = http_get(url, params=params, retries=1)
            data = resp.json()
            if "error" in data:
                err = data["error"]
                last = FetchError("api", "FEMA service error %s: %s" % (err.get("code"), err.get("message")), resp.status, url)
            else:
                return data.get("features", []), resp
        except FetchError as e:
            if e.kind in ("host_blocked", "parse"):
                raise
            last = e
        if attempt < 3:
            time.sleep(pause * (attempt + 1))
    raise last


def _clean(v):
    n = to_number(v)
    return None if n is None or n == SENTINEL else n


def flood_screen(lat, lon):
    """Return (dict of figures and facts, errors). The NFHL can be flaky, so layers fail independently."""
    out, errors = {}, []
    geo = "point %.6f, %.6f (WGS84)" % (lat, lon)
    try:
        feats, resp = _query(28, lon, lat, ZONE_FIELDS)
    except FetchError as e:
        errors.append(("flood_zone", e))
        feats, resp = None, None
    if feats is None:
        out["flood_zone"] = null_fig("The FEMA service did not answer: " + errors[-1][1].message, SOURCE, BASE + "/28", geo)
    elif not feats:
        out["flood_zone"] = null_fig(
            "No flood hazard polygon at this point. This is NOT evidence of low risk: the NFHL does not cover "
            "every area, and unmapped areas have no zone. " + HOW_TO, SOURCE, BASE + "/28", geo, retrieved_at=resp.retrieved_at)
    else:
        zones = []
        for f in feats:
            a = f.get("attributes", {})
            zones.append({"zone": a.get("FLD_ZONE"), "subtype": (a.get("ZONE_SUBTY") or "").strip() or None,
                          "special_flood_hazard_area": {"T": True, "F": False}.get(a.get("SFHA_TF")),
                          "base_flood_elevation_ft": _clean(a.get("STATIC_BFE")),
                          "vertical_datum": (a.get("V_DATUM") or "").strip() or None,
                          "depth_ft": _clean(a.get("DEPTH")), "dfirm_id": a.get("DFIRM_ID")})
        main = zones[0]
        out["flood_zone"] = fig(main["zone"], SOURCE, BASE + "/28", geo, "current effective", "FEMA flood zone code",
                                resp.retrieved_at, zone_detail=main,
                                all_polygons_at_point=zones if len(zones) > 1 else None,
                                note="Datum matters: base flood elevation is in the datum shown (often NGVD29 or NAVD88).")
    try:
        feats, resp = _query(3, lon, lat, PANEL_FIELDS)
        if feats:
            a = feats[0]["attributes"]
            out["firm_panel"] = fig(a.get("FIRM_PAN"), SOURCE, BASE + "/3", geo, "current effective", "FIRM panel number",
                                    resp.retrieved_at, effective_date=ms_to_date(a.get("EFF_DATE")),
                                    panel_type=a.get("PANEL_TYP"), dfirm_id=a.get("DFIRM_ID"))
        else:
            out["firm_panel"] = null_fig("No FIRM panel returned at this point.", SOURCE, BASE + "/3", geo,
                                         retrieved_at=resp.retrieved_at)
    except FetchError as e:
        errors.append(("firm_panel", e))
        out["firm_panel"] = null_fig("The FEMA service did not answer: " + e.message, SOURCE, BASE + "/3", geo)
    try:
        feats, resp = _query(22, lon, lat, JURIS_FIELDS)
        if feats:
            a = feats[0]["attributes"]
            out["community"] = fig(a.get("POL_NAME1"), SOURCE, BASE + "/22", geo, "current effective", "NFIP community name",
                                   resp.retrieved_at, community_id=a.get("CID"))
        else:
            out["community"] = null_fig("No political jurisdiction returned.", SOURCE, BASE + "/22", geo,
                                        retrieved_at=resp.retrieved_at)
    except FetchError as e:
        errors.append(("community", e))
        out["community"] = null_fig("The FEMA service did not answer: " + e.message, SOURCE, BASE + "/22", geo)
    if out["flood_zone"]["value"] is not None:
        try:
            feats, resp = _query(28, lon, lat, "FLD_ZONE,SFHA_TF", distance=BUFFER_METERS)
            zs = sorted(set(f["attributes"].get("FLD_ZONE") for f in feats if f["attributes"].get("FLD_ZONE")))
            sfha = any(f["attributes"].get("SFHA_TF") == "T" for f in feats)
            out["zones_within_%dm" % BUFFER_METERS] = fig(
                zs, SOURCE, BASE + "/28", geo, "current effective", "zone codes", resp.retrieved_at,
                special_flood_hazard_area_within_buffer=sfha,
                note="Geocoded points are interpolated, so a point near a zone boundary can sit in a different zone "
                     "than the parcel. If this list is longer than one zone, check the FIRMette.")
        except FetchError as e:
            errors.append(("zones_within_buffer", e))
    return out, errors
