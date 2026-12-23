---
area_of_interest: City of Philadelphia
category:
- Environment
created: null
license: City of Philadelphia License
maintainer: Dylan Ponticel (PWD)
maintainer_email: dylan.ponticel@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Count of water inlets cleaned, aggregated using the H3 resolution 9 hex bins for visualization for Philly Stat 360.

  Hex bin information:
  Average area: 1,126,125 square feet (0.04 sq miles)
  Average side length: 659 feet
  Average diameter: 1317 feet. \r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Cleaned Water Inlets by Hex Bin (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/02d7dca0cece4195ba2d6d87f3777336_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Cleaned Water Inlets by Hex Bin (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/02d7dca0cece4195ba2d6d87f3777336_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: ''
  format: JSON
  name: Cleaned Water Inlets by Hex Bin (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/02d7dca0cece4195ba2d6d87f3777336_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: ''
  format: API
  name: Cleaned Water Inlets by Hex Bin (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/hex_water_inlets/FeatureServer/0/query?outFields=*&where=1%3D1
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Cleaned Water Inlets by Hex Bin (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_water_inlets_cleaned/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_water_inlets_cleaned/hex_water_inlets_cleaned.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Cleaned Water Inlets by Hex Bin (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_water_inlets_cleaned/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/hex_water_inlets_cleaned/hex_water_inlets_cleaned.pmtiles
- description: ''
  format: HTML
  name: Water Inlets (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/6a074e0d1cc14c5f41b4de46/representationdetails/6a074e0e1cc14c5f41b4fe13/
schema: philadelphia
source: ''
tags:
- Philadelphia Water Department
- Philly Stat 360
time_period: null
title: Cleaned Water Inlets by Hex Bin
usage: Public Use
---
