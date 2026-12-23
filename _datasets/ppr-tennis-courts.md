---
area_of_interest: City of Philadelphia
category:
- Health / Human Services
- Parks / Recreation
created: '2019-06-18'
license: City of Philadelphia License
maintainer: Chris Park
maintainer_email: chris.park@phila.gov
maintainer_link: null
maintainer_phone: null
notes: Displays the locations of tennis courts located within properties maintained
  by Philadelphia Parks and Recreation (PPR).
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Tennis Courts (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: SHP
  name: Tennis Courts (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: Tennis Courts (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: Tennis Courts (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#ppr_tennis_courts
- description: ''
  format: HTML
  name: Tennis Courts (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5ce2faa71f71bc045f20aac7/representationdetails/5ce2faa91f71bc045f20aade/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: PPR Tennis Courts (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tennis_courts/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tennis_courts/ppr_tennis_courts.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: PPR Tennis Courts (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tennis_courts/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tennis_courts/ppr_tennis_courts.pmtiles
schema: philadelphia
source: ''
tags:
- Philadelphia Parks and Recreation
time_period: null
title: PPR Tennis Courts
usage: null
---
