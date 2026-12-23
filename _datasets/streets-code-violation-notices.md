---
area_of_interest: City of Philadelphia
category:
- Environment
- Real Estate / Land Records
created: '2015-01-21'
license: City of Philadelphia License
maintainer: Dominick Cassise
maintainer_email: dominick.cassise@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "A code violation notice is issued from the Streets Department when a person\
  \ has violated one or more codes in the City of Philadelphia or violated one or\
  \ more Streets Department rules and regulations. A code violation notice (CVN) is\
  \ a penalty punishable by a fine up to $300.00.\r\n\r\nAddresses have been generalized\
  \ to the hundred-block level (ie. 1234 Market Street becomes 1200 block of Market\
  \ Street). Please note that the CVN dataset does not include all CVNs. Some are\
  \ issued as paper tickets. As of 2018, a reporting system upgrade is underway. Once\
  \ complete, the City plans to update this information to include all CVNs.\r\n\r\
  \n**Please note that this is a very large dataset. To see all CVNs, download all\
  \ datasets for all years.** \r\n\r\n**If you are comfortable with APIs, you can\
  \ also use the API links to access this data. You can learn more about how to use\
  \ the API at CARTO\u2019s SQL API site and in the CARTO guide in the section on\
  \ making calls to the API.**"
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: Code Violation Notices Metadata
  url: https://metadata.phila.gov/#home/datasetdetails/5543865120583086178c4ead/
- description: ''
  format: HTML
  name: Code Violation Notices - Full Dataset (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#streets_code_violation_notices
- description: ''
  format: CSV
  group: '2026'
  name: Code Violation Notices 2026 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2026-01-01' AND date_added < '2027-01-01'
- description: ''
  format: SHP
  group: '2026'
  name: Code Violation Notices 2026 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2026-01-01' AND date_added < '2027-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2026'
  name: Code Violation Notices 2026 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2026/streets_code_violation_notices.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2026'
  name: Code Violation Notices 2026 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/streets_code_violation_notices.pmtiles
- description: ''
  format: CSV
  group: '2025'
  name: Code Violation Notices 2025 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2025-01-01' AND date_added < '2026-01-01'
- description: ''
  format: SHP
  group: '2025'
  name: Code Violation Notices 2025 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2025-01-01' AND date_added < '2026-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2025'
  name: Code Violation Notices 2025 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2025/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2024'
  name: Code Violation Notices 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2024-01-01' AND date_added < '2025-01-01'
- description: ''
  format: SHP
  group: '2024'
  name: Code Violation Notices 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2024-01-01' AND date_added < '2025-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2024'
  name: Code Violation Notices 2024 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2024/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2023'
  name: Code Violation Notices 2023 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2023-01-01' AND date_added < '2024-01-01'
- description: ''
  format: SHP
  group: '2023'
  name: Code Violation Notices 2023 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2023-01-01' AND date_added < '2024-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2023'
  name: Code Violation Notices 2023 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2023/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2022'
  name: Code Violation Notices 2022 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2022-01-01' AND date_added < '2023-01-01'
- description: ''
  format: SHP
  group: '2022'
  name: Code Violation Notices 2022 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2022-01-01' AND date_added < '2023-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2022'
  name: Code Violation Notices 2022 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2022/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2021'
  name: Code Violation Notices 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2021-01-01' AND date_added < '2022-01-01'
- description: ''
  format: SHP
  group: '2021'
  name: Code Violation Notices 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2021-01-01' AND date_added < '2022-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2021'
  name: Code Violation Notices 2021 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2021/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2020'
  name: Code Violation Notices 2020 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2020-01-01' AND date_added < '2021-01-01'
- description: ''
  format: SHP
  group: '2020'
  name: Code Violation Notices 2020 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2020-01-01' AND date_added < '2021-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2020'
  name: Code Violation Notices 2020 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2020/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2019'
  name: Code Violation Notices 2019 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2019-01-01' AND date_added < '2020-01-01'
- description: ''
  format: SHP
  group: '2019'
  name: Code Violation Notices 2019 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2019-01-01' AND date_added < '2020-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019'
  name: Code Violation Notices 2019 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2019/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2018'
  name: Code Violation Notices 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2018-01-01' AND date_added < '2019-01-01'
- description: ''
  format: SHP
  group: '2018'
  name: Code Violation Notices 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2018-01-01' AND date_added < '2019-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: Code Violation Notices 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2018/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2017'
  name: Code Violation Notices 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2017-01-01' AND date_added < '2018-01-01'
- description: ''
  format: SHP
  group: '2017'
  name: Code Violation Notices 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2017-01-01' AND date_added < '2018-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: Code Violation Notices 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2017/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2016'
  name: Code Violation Notices 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2016-01-01' AND date_added < '2017-01-01'
- description: ''
  format: SHP
  group: '2016'
  name: Code Violation Notices 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2016-01-01' AND date_added < '2017-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: Code Violation Notices 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2016/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2015'
  name: Code Violation Notices 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2015-01-01' AND date_added < '2016-01-01'
- description: ''
  format: SHP
  group: '2015'
  name: Code Violation Notices 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2015-01-01' AND date_added < '2016-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2015'
  name: Code Violation Notices 2015 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2015/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2014'
  name: Code Violation Notices 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2014-01-01' AND date_added < '2015-01-01'
- description: ''
  format: SHP
  group: '2014'
  name: Code Violation Notices 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2014-01-01' AND date_added < '2015-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: Code Violation Notices 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2014/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2013'
  name: Code Violation Notices 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2013-01-01' AND date_added < '2014-01-01'
- description: ''
  format: SHP
  group: '2013'
  name: Code Violation Notices 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2013-01-01' AND date_added < '2014-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2013'
  name: Code Violation Notices 2013 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2013/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2012'
  name: Code Violation Notices 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2012-01-01' AND date_added < '2013-01-01'
- description: ''
  format: SHP
  group: '2012'
  name: Code Violation Notices 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2012-01-01' AND date_added < '2013-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2012'
  name: Code Violation Notices 2012 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2012/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2011'
  name: Code Violation Notices 2011 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2011-01-01' AND date_added < '2012-01-01'
- description: ''
  format: SHP
  group: '2011'
  name: Code Violation Notices 2011 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2011-01-01' AND date_added < '2012-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2011'
  name: Code Violation Notices 2011 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2011/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2010'
  name: Code Violation Notices 2010 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2010-01-01' AND date_added < '2011-01-01'
- description: ''
  format: SHP
  group: '2010'
  name: Code Violation Notices 2010 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2010-01-01' AND date_added < '2011-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2010'
  name: Code Violation Notices 2010 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2010/streets_code_violation_notices.parquet
- description: ''
  format: CSV
  group: '2009'
  name: Code Violation Notices 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM streets_code_violation_notices
    WHERE date_added >= '2009-01-01' AND date_added < '2010-01-01'
- description: ''
  format: SHP
  group: '2009'
  name: Code Violation Notices 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=streets_code_violation_notices&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM streets_code_violation_notices WHERE date_added >= '2009-01-01' AND date_added < '2010-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2009'
  name: Code Violation Notices 2009 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2009/streets_code_violation_notices.parquet
schema: philadelphia
source: ''
tags:
- Streets Department
time_period: null
title: Streets Dept Code Violation Notices
usage: null
---
