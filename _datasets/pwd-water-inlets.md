---
area_of_interest: City of Philadelphia
category:
- Environment
created: '2014-12-08'
license: City of Philadelphia License
maintainer: Larry Szarek
maintainer_email: Larry.Szarek@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "This point layer contains all the wastewater and stormwater inlets in Philadelphia\
  \ with latitude and longitude coordinates. \r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
redirect_from:
- /datasets/water-inlets/
resources:
- description: ''
  format: HTML
  name: Water Inlets (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543864920583086178c4e87/representationdetails/55438a889b989a05172d0d07/
- description: ''
  format: CSV
  name: Water Inlets (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: SHP
  name: Water Inlets (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: Water Inlets (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: Water Inlets (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#inlets
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Water Inlets (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_inlets/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_inlets/pwd_inlets.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Water Inlets (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_inlets/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_inlets/pwd_inlets.pmtiles
schema: philadelphia
source: ''
tags:
- Philadelphia Water Department
- visualization
time_period: null
title: Water Inlets
usage: Public Use
---
