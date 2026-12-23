---
area_of_interest: City of Philadelphia
category:
- Environment
- Health / Human Services
created: null
license: City of Philadelphia License
maintainer: mos@phila.gov
maintainer_email: ''
maintainer_link: null
maintainer_phone: null
notes: "Number of bad AQI (air quality index) days, dating back to 1990."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Air Quality Index Days (CSV)
  url: https://data.phila.gov/carto/api/v2/sql?q=SELECT+*+FROM+air_quality_index_days&filename=air_quality_index_days&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: HTML
  name: Air Quality Index Days (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#air_quality_index_days
- description: 'Update Frequency: Annually'
  format: HTML
  name: Air Quality Index Days (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/55f6ddb7486f67ee03d23200/representationdetails/55f7396b4ce634b5155fa5eb/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: Air Quality Index Days (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/air_quality_index_days/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/air_quality_index_days/air_quality_index_days.parquet
schema: philadelphia
source: ''
tags:
- Office of Sustainability
time_period: null
title: Air Quality Index Days
usage: null
---
