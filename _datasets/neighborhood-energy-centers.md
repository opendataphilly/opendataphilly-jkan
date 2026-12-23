---
area_of_interest: City of Philadelphia
category:
- Environment
- Health / Human Services
created: '2019-05-22'
license: City of Philadelphia License
maintainer: Portia Egan
maintainer_email: portia.egan@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "DHCD supports the Energy Coordinating Agency\u2019s (ECA) Neighborhood Energy\
  \ Centers, through which residents can complete applications to seek bill payment\
  \ assistance, learn how to conserve water, gas and electricity, and obtain energy\
  \ counseling."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Neighborhood Energy Centers (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: SHP
  name: Neighborhood Energy Centers (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: Neighborhood Energy Centers (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: Neighborhood Energy Centers (API)
  url: https://phl.carto.com/api/v2/sql?q=select+*+from+neighborhood_energy_centers
- description: ''
  format: HTML
  name: Neighborhood Energy Centers (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/5cdace7d97ffd6000baedab5/representationdetails/5cdace7f97ffd6000baedab9/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Neighborhood Energy Centers (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/neighborhood_energy_centers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/neighborhood_energy_centers/neighborhood_energy_centers.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Neighborhood Energy Centers (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/neighborhood_energy_centers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/neighborhood_energy_centers/neighborhood_energy_centers.pmtiles
schema: philadelphia
source: ''
tags:
- neighborhoods
- energy
- utilities
- water
- gas
- electricity
time_period: null
title: Neighborhood Energy Centers
usage: null
---
