---
area_of_interest: City of Philadelphia
category:
- Environment
- Health / Human Services
- Parks / Recreation
created: '2019-06-18'
license: City of Philadelphia License
maintainer: Chris Park
maintainer_email: chris.park@phila.gov
maintainer_link: null
maintainer_phone: null
notes: Displays the locations of adult exercise equipment located within or are maintained
  by Philadelphia Parks and Recreation (PPR).
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: PPR Adult Exercise Equipment (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+ppr_adult_exercise_equipment&filename=ppr_adult_exercise_equipment&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: SHP
  name: PPR Adult Exercise Equipment (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_adult_exercise_equipment&filename=ppr_adult_exercise_equipment&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: PPR Adult Exercise Equipment (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_adult_exercise_equipment&filename=ppr_adult_exercise_equipment&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: PPR Adult Exercise Equipment (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#ppr_adult_exercise_equipment
- description: ''
  format: HTML
  name: PPR Adult Exercise Equipment (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5ce2e5bf7be0b90007a9fd88/representationdetails/5ce2e5c07be0b90007a9fda0/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: PPR Adult Exercise Equipment (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_adult_exercise_equipment/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_adult_exercise_equipment/ppr_adult_exercise_equipment.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: PPR Adult Exercise Equipment (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_adult_exercise_equipment/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_adult_exercise_equipment/ppr_adult_exercise_equipment.pmtiles
schema: philadelphia
source: ''
tags:
- Philadelphia Parks and Recreation
time_period: null
title: PPR Adult Exercise Equipment
usage: null
---
