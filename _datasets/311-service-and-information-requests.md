---
area_of_interest: City of Philadelphia
category:
- Environment
- Health / Human Services
- Transportation
created: null
license: City of Philadelphia License
maintainer: ''
maintainer_email: '311datarequest@phila.gov'
maintainer_link: null
maintainer_phone: null
notes: "This represents all service and information requests since December 8th, 2014\
  \ submitted to Philly311 via the 311 mobile application, calls, walk-ins, emails,\
  \ the 311 website or social media. \r\n\r\n**Please note that this is a very large\
  \ dataset. Unless you are comfortable working with APIs, we recommend using the\
  \ [visualization](https://data.phila.gov/visualizations/311-requests/) to explore\
  \ the data.**\r\n\r\nIf you are comfortable with APIs, you can also use the API\
  \ links to access this data. You can learn more about how to use the API at [Carto\u2019\
  s SQL API site](https://carto.com/developers/sql-api/)  and in the [CARTO guide\
  \ in the section on making calls to the API](https://carto.com/developers/sql-api/guides/making-calls/).**"
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: 311 Requests (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543864d20583086178c4e98/representationdetails/5762e19fa237544b2ecfe722/
- description: ''
  format: HTML
  name: 311 Requests - Full Dataset (Visualization)
  url: https://data.phila.gov/visualizations/311-requests/
- description: ''
  format: HTML
  name: 311 Requests - Full Dataset (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#public_cases_fc
- description: ''
  format: CSV
  group: '2026'
  name: 311 Requests for 2026 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272026-01-01%27%20AND%20requested_datetime%20%3C%20%272027-01-01%27
- description: ''
  format: SHP
  group: '2026'
  name: 311 Requests for 2026 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2026-01-01' AND requested_datetime
    < '2027-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2026'
  name: 311 Requests for 2026 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2026/service_requests_311.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2026'
  name: 311 Requests for 2026 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/service_requests_311.pmtiles
- description: ''
  format: CSV
  group: '2025'
  name: 311 Requests for 2025 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272025-01-01%27%20AND%20requested_datetime%20%3C%20%272026-01-01%27
- description: ''
  format: SHP
  group: '2025'
  name: 311 Requests for 2025 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2025-01-01' AND requested_datetime
    < '2026-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2025'
  name: 311 Requests for 2025 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2025/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2024'
  name: 311 Requests for 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272024-01-01%27%20AND%20requested_datetime%20%3C%20%272025-01-01%27
- description: ''
  format: SHP
  group: '2024'
  name: 311 Requests for 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2024-01-01' AND requested_datetime
    < '2025-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2024'
  name: 311 Requests for 2024 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2024/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2023'
  name: 311 Requests for 2023 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272023-01-01%27%20AND%20requested_datetime%20%3C%20%272024-01-01%27
- description: ''
  format: SHP
  group: '2023'
  name: 311 Requests for 2023 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2023-01-01' AND requested_datetime
    < '2024-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2023'
  name: 311 Requests for 2023 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2023/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2022'
  name: 311 Requests for 2022 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272022-01-01%27%20AND%20requested_datetime%20%3C%20%272023-01-01%27
- description: ''
  format: SHP
  group: '2022'
  name: 311 Requests for 2022 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2022-01-01' AND requested_datetime
    < '2023-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2022'
  name: 311 Requests for 2022 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2022/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2021'
  name: 311 Requests for 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272021-01-01%27%20AND%20requested_datetime%20%3C%20%272022-01-01%27
- description: ''
  format: SHP
  group: '2021'
  name: 311 Requests for 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2021-01-01' AND requested_datetime
    < '2022-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2021'
  name: 311 Requests for 2021 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2021/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2020'
  name: 311 Requests for 2020 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2020-01-01' AND requested_datetime
    < '2021-01-01'
- description: ''
  format: SHP
  group: '2020'
  name: 311 Requests for 2020 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2020-01-01' AND requested_datetime
    < '2021-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2020'
  name: 311 Requests for 2020 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2020/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2019'
  name: 311 Requests for 2019 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2019-01-01' AND requested_datetime
    < '2020-01-01'
- description: ''
  format: SHP
  group: '2019'
  name: 311 Requests for 2019 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2019-01-01' AND requested_datetime
    < '2020-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019'
  name: 311 Requests for 2019 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2019/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2018'
  name: 311 Requests for 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2018-01-01' AND requested_datetime
    < '2019-01-01'
- description: ''
  format: SHP
  group: '2018'
  name: 311 Requests for 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2018-01-01' AND requested_datetime
    < '2019-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: 311 Requests for 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2018/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2017'
  name: 311 Requests for 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2017-01-01' AND requested_datetime
    < '2018-01-01'
- description: ''
  format: SHP
  group: '2017'
  name: 311 Requests for 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2017-01-01' AND requested_datetime
    < '2018-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: 311 Requests for 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2017/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2016'
  name: 311 Requests for 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2016-01-01' AND requested_datetime
    < '2017-01-01'
- description: ''
  format: SHP
  group: '2016'
  name: 311 Requests for 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2016-01-01' AND requested_datetime
    < '2017-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: 311 Requests for 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2016/service_requests_311.parquet
- description: ''
  format: CSV
  group: '2015'
  name: 311 Requests for 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2015-01-01' AND requested_datetime
    < '2016-01-01'
- description: ''
  format: SHP
  group: '2015'
  name: 311 Requests for 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2015-01-01' AND requested_datetime
    < '2016-01-01'
- description: ''
  format: CSV
  group: '2014'
  name: 311 Requests for 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2014-01-01' AND requested_datetime
    < '2015-01-01'
- description: ''
  format: SHP
  group: '2014'
  name: 311 Requests for 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM public_cases_fc WHERE requested_datetime >= '2014-01-01' AND requested_datetime
    < '2015-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: 311 Requests for 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2014/service_requests_311.parquet
schema: philadelphia
source: ''
tags:
- maintenance
- repairs
- information requests
time_period: null
title: 311 Service and Information Requests
usage: null
---
