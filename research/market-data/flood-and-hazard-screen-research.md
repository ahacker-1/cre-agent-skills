# Flood and Hazard Screen Research

## Purpose

- Supports `skills/market-data/flood-and-hazard-screen.md`
- Records how FEMA's National Flood Hazard Layer is queried, what its fields mean, and the failure modes seen in live testing
- Intended users: acquisitions and diligence teams who need a sourced FEMA read before ordering a determination

## U.S.-Only Assumptions

- Geography: U.S. areas mapped in the NFHL. FEMA states the layer covers over 90 percent of the U.S. population; unmapped areas return nothing.
- Deal type: any U.S. real estate. The skill is a screen, not a determination.
- Market assumptions: none.
- Legal and accounting assumptions: not engineering, insurance, legal or lending advice; lender requirements depend on the loan and zone.

## Source Table

| Source | Publisher | URL | Publish Date | Access Date | Source Type | Notes |
|---|---|---|---|---|---|---|
| National Flood Hazard Layer | FEMA | https://www.fema.gov/flood-maps/national-flood-hazard-layer | 2025-04-03 | 2026-12-24 | Primary government | Current effective data; official uses go through the Map Service Center, NFHL viewer, FIRMettes; preliminary data in separate viewers |
| Flood Zones glossary | FEMA | https://www.fema.gov/glossary/flood-zones | 2020-07-08 | 2026-12-24 | Primary government | SFHA definition and zone labels; moderate and minimal hazard areas |
| NFHL MapServer | FEMA | https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer | live service | 2026-12-24 | Primary government (service metadata) | Layers 28, 3, 22; field names; maximum 2,000 records a query |
| Geocoding Services API | U.S. Census Bureau | https://geocoding.geo.census.gov/geocoder/Geocoding_Services_API.html | 2026-02 | 2026-12-24 | Primary government | Source of the point; coordinates interpolated |

## Key Findings

- Live run 2026-12-24 at the geocoded point for 600 Biscayne Blvd, Miami: Zone AE, special flood hazard area true, base flood elevation 9.0 ft (NGVD29), FIRM panel 12086C0314L effective 2009-09-11, community City of Miami; zones within 60 meters: AE and X. At 20 W 34th St, New York: Zone X, panel 3604970201F, community City of New York, no other zone within 60 meters.
- The service answered HTTP 400 or reset the connection on some valid requests, including with `outFields=*`. Explicit field lists plus up to four tries returned results each time. The tool keeps explicit field lists and retries; a layer that still fails is reported null with the reason.
- FEMA states the zone definitions: SFHA is the area inundated by the 1 percent annual chance flood; Zone B and shaded X lie between that and the 0.2 percent chance flood; Zone C and unshaded X are minimal hazard.
- Elevation, depth and velocity fields use -9999 for not available.
- The panel's preliminary-date field uses a year-9999 sentinel; the tool turns it into null.

## Benchmark and Formula Decisions

- Freeboard = lowest floor elevation - base flood elevation, same datum only. No datum conversion is attempted, because the offset varies by place.
- The 60 meter buffer is a screening choice, not a FEMA standard. It exists because an interpolated geocode can be off by more than that; the skill says to confirm the building location when the list has more than one zone.

## Conflicting Source Resolution

- The existing Environmental Review skill's flood table says Zone X needs no flood insurance. FEMA's glossary describes zone hazard only; insurance requirements depend on lender and loan. The new skill declines to state insurance requirements. The existing table is outside this pack and is flagged in the handoff file, not edited.

## Edge Cases and Red Flags

- Point on a zone boundary; building footprints that span zones.
- Panels effective many years ago.
- Empty result in an unmapped area.
- Layers failing independently, leaving a partial answer.

## Open Questions

- FEMA publishes no rate limit on the pages read. The tool makes at most a handful of requests per address.
- Standard asks 10 or more sources with at least 3 primary. This note lists 4, all primary government. That is below the standard. The skill wraps one public map service and its definitions; no secondary commentary was added to reach the count. Adding the NFHL technical mapping guidance and the NFIP community status data would be the next honest additions.
