---
area_of_interest: City of Philadelphia
category:
- Public Safety
created: '2016-04-21'
license: City of Philadelphia License
maintainer: publicsafetygis@phila.gov
maintainer_email: publicsafetygis@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "City-wide shooting victims, including Police Officer-involved shootings"
metadata_modified: 2026-12-16
modified: null
organization: City of Philadelphia
resources:
- description: Guided tour of the data, contextualized with other datasets
  format: HTML
  name: Shooting Victims (Map Journal)
  url: http://philadelphia.maps.arcgis.com/apps/MapJournal/index.html?appid=d498be2dde18426193679f5e9ce0e6e5
- description: ''
  format: HTML
  name: Shooting Victims (Visualization)
  url: https://data.phila.gov/visualizations/shooting-victims/
- description: ''
  format: CSV
  name: Shooting Victims (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+shootings&filename=shootings&format=csv&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: Shooting Victims (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+shootings&filename=shootings&format=geojson&skipfields=cartodb_id
- description: ''
  format: SHP
  name: Shooting Victims (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+shootings&filename=shootings&format=shp&skipfields=cartodb_id
- description: ''
  format: HTML
  name: Shooting Victims (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#shootings
- description: ''
  format: HTML
  name: Shooting Victims (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5719551277d6389f3005a610/representationdetails/5719551277d6389f3005a614/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Shooting Victims (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/shooting_victims/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/shooting_victims/shooting_victims.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Shooting Victims (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/shooting_victims/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/shooting_victims/shooting_victims.pmtiles
schema: philadelphia
source: ''
tags:
- Philadelphia Police Department
time_period: null
title: Shooting Victims
usage: null
---
