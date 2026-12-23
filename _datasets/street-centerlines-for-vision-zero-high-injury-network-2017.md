---
area_of_interest: City of Philadelphia
category:
- Public Safety
- Transportation
created: '2017-10-02'
license: City of Philadelphia License
maintainer: ''
maintainer_email: ''
maintainer_link: null
maintainer_phone: null
notes: "This dataset contains a modified version of street centerlines used for spatial\
  \ analysis to derive the High Injury Network (HIN). This version has been arrived\
  \ at, using steps described in the methodology for High Injury Network. See the\
  \ Metadata link for an attached PDF describing the methodology.\r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: 2017 Street Centerlines for HIN (Visualization)
  url: https://cityofphiladelphia.carto.com/u/phl/builder/0ab7fcb5-6d75-434f-807b-a555257b10f7/embed
- description: ''
  format: CSV
  name: 2017 Street Centerlines for HIN (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+streetcenterline_hin&filename=streetcenterline_hin&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: SHP
  name: 2017 Street Centerlines for HIN (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+streetcenterline_hin&filename=streetcenterline_hin&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: 2017 Street Centerlines for HIN (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+streetcenterline_hin&filename=streetcenterline_hin&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: 2017 Street Centerlines for HIN (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#streetcenterline_hin
- description: ''
  format: HTML
  name: 2017 Street Centerlines for HIN (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/59d24da9379d9e2cdb6fc34e/representationdetails/59d24daa379d9e2cdb6fc355/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Street Centerlines for Vision Zero High Injury Network 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/transportation/streetcenterline_hin/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/transportation/streetcenterline_hin/streetcenterline_hin.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Street Centerlines for Vision Zero High Injury Network 2017 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/transportation/streetcenterline_hin/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/transportation/streetcenterline_hin/streetcenterline_hin.pmtiles
schema: philadelphia
source: ''
tags:
- injury
- office of transportation and infrastructure systems
- streets
time_period: null
title: Street Centerlines for Vision Zero High Injury Network 2017
usage: null
---
