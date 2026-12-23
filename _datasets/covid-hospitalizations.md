---
area_of_interest: City of Philadelphia
category:
- Health / Human Services
created: null
license: City of Philadelphia License
maintainer: PublicHealthInfo@phila.gov
maintainer_email: PublicHealthInfo@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "***COVID datasets are now a snapshot in time from 2020 - December 2024.***\r\n\r\n
  A break down by census categories of the hospitalizations to date within the city limits."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: COVID Hospitalizations by Week 03/2020 - 12/2024 (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/1d9ad02a336b446cb1fa29af055cc32f_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description:
  format: API
  name: COVID Hospitalizations by Week 03/2020 - 12/2024 (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/covid_hospitalizations_by_week/FeatureServer/0/query?outFields=*&where=1%3D1
- description:
  format: HTML
  name: COVID Hospitalizations by Week 03/2020 - 12/2024 (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5efb5dc2bec0b10015172d9b/representationdetails/64593ee12225ed00283f2c2b/
- description:
  format: CSV
  name: 2020 - 2024 COVID Hospitalizations by ZIP (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=covid_hospitalizations_by_zip&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM covid_hospitalizations_by_zip
- description: ''
  format: SHP
  name: 2020 - 2024 COVID Hospitalizations by ZIP (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_hospitalizations_by_zip&filename=covid_hospitalizations_by_zip&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  name: 2020 - 2024 COVID Hospitalizations by ZIP (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_hospitalizations_by_zip&filename=covid_hospitalizations_by_zip&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  name: 2020 - 2024 COVID Hospitalizations by ZIP (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#covid_hospitalizations_by_zip
- description: ''
  format: HTML
  name: 2020 - 2024 COVID Hospitalizations by ZIP (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5efb5dc2bec0b10015172d9b/representationdetails/5efb6f4a2f3c4c00199b0c84/
- description: ''
  format: CSV
  name: 2020 - 2024 COVID Hospitalizations by Race (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=covid_hospitalizations_by_race&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM covid_hospitalizations_by_race
- description: ''
  format: API
  name: 2020 - 2024 COVID Hospitalizations by Race (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#covid_hospitalizations_by_race
- description: ''
  format: HTML
  name: 2020 - 2024 COVID Hospitalizations by Race (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5efb5dc2bec0b10015172d9b/representationdetails/5efb6a69ccf2e10015ba4010/
- description: ''
  format: CSV
  name: 2020 - 2024 COVID Hospitalizations by Age (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=covid_hospitalizations_by_age&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM covid_hospitalizations_by_age
- description: ''
  format: API
  name: 2020 - 2024 COVID Hospitalizations by Age (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#covid_hospitalizations_by_age
- description: ''
  format: HTML
  name: 2020 - 2024 COVID Hospitalizations by Age (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5efb5dc2bec0b10015172d9b/representationdetails/5efcee1236f87e001524346a/
- description: ''
  format: CSV
  name: 2020 - 2024 COVID Hospitalizations by Sex (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=covid_hospitalizations_by_sex&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM covid_hospitalizations_by_sex
- description: ''
  format: API
  name: 2020 - 2024 COVID Hospitalizations by Sex (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#covid_hospitalizations_by_sex
- description: ''
  format: HTML
  name: 2020 - 2024 COVID Hospitalizations by Sex (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5efb5dc2bec0b10015172d9b/representationdetails/5efcee5029365900154eb2f6/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: COVID Hospitalizations (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_hospitalizations_by_week/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_hospitalizations_by_week/covid_hospitalizations_by_week.parquet
schema: philadelphia
source: ''
tags:
- COVID-19
- Philadelphia Department of Public Health
time_period: null
title: COVID Hospitalizations
usage: null
---
