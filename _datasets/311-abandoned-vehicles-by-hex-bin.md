---
area_of_interest: City of Philadelphia
category:
- Environment
- Transportation
created: null
license: City of Philadelphia License
maintainer: ''
maintainer_email: "james.morse@phila.gov"
maintainer_link: null
maintainer_phone: null
notes: "Count of 311 reports for abandoned vehicles aggregated hex bins for visualization for Philly Stat 360. \
Each hexbin is approximately 659 feet on each side or approximately 0.04 sq miles or 4 city blocks."
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
redirect_from:
- /datasets/311-abandoned-vehicles/
resources:
- description: ''
  format: CSV
  name: Abandoned Vehicles by Hex Bins (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/c5f6453265b244c981a522cf4e8f85b8_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Abandoned Vehicles by Hex Bins (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/c5f6453265b244c981a522cf4e8f85b8_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Abandoned Vehicles by Hex Bins (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/c5f6453265b244c981a522cf4e8f85b8_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: ''
  format: HTML
  name: Abandoned Vehicles by Hex Bins (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/hex_abandoned_vehicles/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Abandoned Vehicles by Hex Bins (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/5543864d20583086178c4e98/representationdetails/675a0c727cd90802cb96d6dc/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: 311 Abandoned Vehicles by Hex Bins (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_abandoned_vehicles/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_abandoned_vehicles/hex_abandoned_vehicles.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: 311 Abandoned Vehicles by Hex Bins (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_abandoned_vehicles/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_abandoned_vehicles/hex_abandoned_vehicles.pmtiles
schema: philadelphia
source: ''
tags:
- abandoned vehicles
- vehicles
- information requests
- '311'
time_period: null
title: 311 Abandoned Vehicles by Hex Bins
usage: null
---
