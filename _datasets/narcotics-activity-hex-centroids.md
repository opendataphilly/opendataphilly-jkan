---
area_of_interest: City of Philadelphia
category:
- Health / Human Services
- Public Safety
created: null
license: City of Philadelphia License
maintainer: Philly Stat 360
maintainer_email: henry.bernberg@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "This dataset represents summarized police activity related to narcotics, including specific actions, values of narcotics seized,
  cash seized, guns seized, and arrests. Data is aggregated by hex grid and displayed as the centroid point for each grid cell. Source
  datasets are geocoded differently, so events near the perimeter of grid cells may be counted in the neighboring cell from where it actually
  occured."
metadata_modified: 2026-12-22
modified: R/P1M
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Narcotics Activity Hex Centroids (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/fa192bf1d10342388d26d5a8532a322a_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Narcotics Activity Hex Centroids (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/fa192bf1d10342388d26d5a8532a322a_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: ''
  format: GeoJSON
  name: Narcotics Activity Hex Centroids (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/fa192bf1d10342388d26d5a8532a322a_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: ''
  format: API
  name: Narcotics Activity Hex Centroids (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/narcotics_hex_centroids/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Narcotics Activity Hex Centroids (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/69a71d80da744afce4ea918d/representationdetails/69a71d80da744afce4ea919e/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Narcotics Activity Hex Centroids (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/narcotics_hex_centroids/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/narcotics_hex_centroids/narcotics_hex_centroids.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Narcotics Activity Hex Centroids (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/narcotics_hex_centroids/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/narcotics_hex_centroids/narcotics_hex_centroids.pmtiles
schema: philadelphia
source: ''
tags:
- Philly Stat 360
- Narcotics
time_period: null
title: Narcotics Activity Hex Centroids
usage: Public Use
---
