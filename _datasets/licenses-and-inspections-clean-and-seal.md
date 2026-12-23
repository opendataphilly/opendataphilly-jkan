---
area_of_interest: City of Philadelphia
category:
- Planning / Zoning
- Real Estate / Land Records
created: '2016-09-22'
license: City of Philadelphia License
maintainer: ligisteam@phila.gov
maintainer_email: LIGISTEAM@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Address, date of abatement, and more for properties that have been cleaned\
  \ and sealed by the L&I Clean & Seal Unit.\r\n\r\n\r\
  \n"
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: L&I Clean and Seal (Visualization)
  url: https://data.phila.gov/visualizations/li-clean-seal/
- description: ''
  format: CSV
  name: L&I Clean and Seal (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+clean_seal&filename=clean_seal&format=csv&skipfields=cartodb_id
- description: ''
  format: SHP
  name: L&I Clean and Seal (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+clean_seal&filename=clean_seal&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: L&I Clean and Seal (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+clean_seal&filename=clean_seal&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: L&I Clean and Seal (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#clean_seal
- description: ''
  format: HTML
  name: L&I Clean and Seal (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca725c4ae4cd66d3ff68/representationdetails/5e9875c5e5e4450016073dd3/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Licenses and Inspections Clean and Seal (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_clean_seal/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_clean_seal/li_clean_seal.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Licenses and Inspections Clean and Seal (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_clean_seal/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_clean_seal/li_clean_seal.pmtiles
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
time_period: null
title: Licenses and Inspections Clean and Seal
usage: null
---
