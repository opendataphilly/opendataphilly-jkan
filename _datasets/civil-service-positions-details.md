---
area_of_interest: City of Philadelphia
category:
- Budget / Finance
- Economy
created: null
license: City of Philadelphia License
maintainer: Jerome Lomax
maintainer_email: jerome.lomax@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "These datasets show job classification and pay ranges details about Civil\
  \ Service positions approved by the Civil Service commission and Administrative\
  \ board."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Job Classifications (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=job_class&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM hr_job_class
- description: ''
  format: API
  name: Job Classifications (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#hr_job_class
- description: ''
  format: HTML
  name: Job Classifications (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/62fe7bbd4fc5860021be5c87/representationdetails/62fe7d383bf07a0021232f6b/
- description: ''
  format: CSV
  name: Pay Ranges (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=pay_range&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM hr_pay_range
- description: ''
  format: API
  name: Pay Ranges (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#hr_pay_range
- description: ''
  format: HTML
  name: Pay Ranges (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/62fe7bbd4fc5860021be5c87/representationdetails/630651053330120025907856/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Pay Ranges'
  name: Pay Ranges (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/hr_pay_range/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/hr_pay_range/hr_pay_range.parquet
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Job Classes'
  name: Civil Service Positions Details - Job Classes (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/hr_job_class/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/hr_job_class/hr_job_class.parquet
schema: philadelphia
source: ''
tags:
- civil service
- job classification
time_period: null
title: Civil Service Positions Details
usage: null
---
