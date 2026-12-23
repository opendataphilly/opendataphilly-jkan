---
area_of_interest: City of Philadelphia
category:
- Public Safety
- Transportation
created: '2014-12-08'
license: City of Philadelphia License
maintainer: null
maintainer_email: 'max.steinbrenner@phila.gov'
maintainer_link: null
maintainer_phone: null
notes: "Locations of red light cameras maintained by the Philadelphia Parking Authority."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: Red Light Camera Metadata
  url: https://metadata.phila.gov/#home/datasetdetails/642c46cc3abbf20028cd577a/
- description: ''
  format: CSV
  name: Red Light Cameras (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+red_light_camera_locations&filename=red_light_camera_locations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: HTML
  name: Red Light Cameras (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#red_light_camera_locations
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: Red Light Cameras (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/red_light_camera_locations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/red_light_camera_locations/red_light_camera_locations.parquet
schema: philadelphia
source: ''
tags:
- Philadelphia Parking Authority
- traffic safety
time_period: null
title: Red Light Cameras
usage: Public Use
---
