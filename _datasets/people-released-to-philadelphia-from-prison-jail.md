---
area_of_interest: City of Philadelphia
category:
- Health / Human Services
- Public Safety
created: '2018-03-08'
license: City of Philadelphia License
maintainer: Aviva Tevah
maintainer_email: Aviva.Tevah@Phila.gov
maintainer_link: null
maintainer_phone: null
notes: "This dataset includes people released to Philadelphia from the Philadelphia\
  \ Department of Prisons (PDP) and the Pennsylvania Department of Correction (PA\
  \ DOC). Individual-level data for releases from Federal (BOP) incarceration was\
  \ not available, and makes up less than 2% of people released to Philadelphia in\
  \ the year analyzed. The dataset also only includes people released to Philadelphia\
  \ who have been charged with a criminal non-summary type offense in the Philadelphia\
  \ adult criminal justice system."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: 'Update Frequency: Annually'
  format: HTML
  name: 2015 Releases (Visualization)
  url: https://data.phila.gov/visualizations/prison-releases/
- description: 'Update Frequency: Annually'
  format: CSV
  name: 2015 releases (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+pdp_state_releases&filename=pdp_state_releases&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: 'Update Frequency: Annually'
  format: SHP
  name: ' 2015 releases (SHP)'
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+pdp_state_releases&filename=pdp_state_releases&format=shp&skipfields=cartodb_id
- description: 'Update Frequency: Annually'
  format: GeoJSON
  name: 2015 releases (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+pdp_state_releases&filename=pdp_state_releases&format=geojson&skipfields=cartodb_id
- description: 'Update Frequency: Annually'
  format: API
  name: ' 2015 releases (API)'
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#pdp_state_releases
- description: 'Update Frequency: As needed'
  format: HTML
  name: 2015 releases (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5aa2d3a0fa1ccb42fc2b00df/representationdetails/5aa2d3a1fa1ccb42fc2b00e3/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: People Released to Philadelphia from Prison & Jail (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pdp_state_releases/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pdp_state_releases/pdp_state_releases.parquet
schema: philadelphia
source: ''
tags:
- Office of Criminal Justice
time_period: null
title: People Released to Philadelphia from Prison & Jail
usage: null
---
