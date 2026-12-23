---
area_of_interest: City of Philadelphia
category:
- Economy
created: null
license: City of Philadelphia License
maintainer: 'Philly Stat 360'
maintainer_email: dylan.ponticel@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Count of Commerce grants aggregated using H3 resolution 9 hex bins for visualization for Philly Stat 360. Commerce grants include:
  -Philadelphia Business Lending Network Incentive Grant Program
  -Catalyst Fund
  -Quality Jobs Program
  -Fair Chance Hiring Initiative
  -Neighborhood Funding Stream Program

  Hex bin information:
  Average area: 1126125 sq feet (0.04 sq miles)
  Average side length: 659 feet
  Average diameter: 1317 feet"
metadata_modified: 2026-12-22
modified: '2025-04-23'
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Commerce Grants by Hex Bin (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/b3cf64b7f392412cb33539c17795e345_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Commerce Grants by Hex Bin (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/b3cf64b7f392412cb33539c17795e345_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: ''
  format: GeoJSON
  name: Commerce Grants by Hex Bin (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/b3cf64b7f392412cb33539c17795e345_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: ''
  format: API
  name: Commerce Grants by Hex Bin (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/hex_commerce_grants/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Commerce Grants by Hex Bin (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/69ea312a0196f96b74204895/representationdetails/69ea312a0196f96b742048a9/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Commerce Grants by Hex Bin (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/hex_commerce_grants.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Commerce Grants by Hex Bin (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/hex_commerce_grants/hex_commerce_grants.pmtiles
schema: philadelphia
source: ''
tags:
- Commerce Department
- grants
- financial assistance
- small business
time_period: null
title: Commerce Grants by Hex Bin
usage: null
---
