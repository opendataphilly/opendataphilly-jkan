---
area_of_interest: City of Philadelphia
category:
- Arts / Culture / History
- Economy
- Health / Human Services
- Planning / Zoning
created: '2020-07-02'
license: City of Philadelphia License
maintainer: Dan Whaland
maintainer_email: daniel.whaland@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Locations and basic information on public art that is part of the Percent\
  \ for Art program. Updated as needed. \r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Percent for Art Locations (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=percent_for_art_public&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM percent_for_art_public
- description: ''
  format: SHP
  name: ' Percent for Art Locations (SHP)'
  url: https://phl.carto.com/api/v2/sql?filename=percent_for_art_public&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM percent_for_art_public
- description: ''
  format: GeoJSON
  name: Percent for Art Locations (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?filename=percent_for_art_public&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+percent_for_art_public
- description: ''
  format: API
  name: '#percent_for_art_public'
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#percent_for_art_public
- description: ''
  format: HTML
  name: Percent for Art Locations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5ee1478f01459a00156f153f/representationdetails/5ee147f501459a00156f201f/?view_287_page=1
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Percent for Art Locations (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/percent_for_art_public/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/percent_for_art_public/percent_for_art_public.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Percent for Art Locations (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/percent_for_art_public/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/percent_for_art_public/percent_for_art_public.pmtiles
schema: philadelphia
source: ''
tags:
- Department of Planning and Development
time_period: null
title: Percent for Art Locations
usage: null
---
