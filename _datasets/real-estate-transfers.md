---
area_of_interest: 'City of Philadelphia'
category:
- Economy
- Planning / Zoning
- Real Estate / Land Records
created: '2018-01-31'
license: City of Philadelphia License
maintainer: Alex Waldman
maintainer_email: alex.waldman@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "The Department of Records (DOR) published data for all documents recorded\
  \ since December 06, 1999, including all real estate transfers in Philadelphia.\
  \ Document type, grantor, and grantee information is presented by address for each\
  \ transaction. More specifically, the real estate transfers data shows the dates\
  \ and location of property sales, deeds, mortgages, and sheriff deeds, and includes\
  \ associated data, such as any realty transfer tax paid.  This table contains both\
  \ raw source data as well as calculated and geocoded/data fields. \r\n\r\n

  **Please\
  \ note that this is a very large dataset and Excel will *not* load all of the records.\
  \ If you're only comfortable with Excel, please use either the links for individual\
  \ years, or the [data visualization](https://data.phila.gov/visualizations/real-estate-transfers)\
  \ which allows you to filter the dataset by your specific interests (i.e. a zip\
  \ code) and then export a custom CSV from the table at the bottom of the visualization.\
  \ We provide the CSV of All Years mostly for developers to use when coding.\r\n\
  If you are comfortable with APIs, you could also use the API links to access this\
  \ data. You can learn more about how to use the API at [Carto\u2019s SQL API site](https://carto.com/developers/sql-api/)\
  \  and in the [Carto guide in the section on making calls to the API](https://carto.com/developers/sql-api/guides/making-calls/).** \n\n
  If you are looking for individual deed records, they are available from the \
  PhilaDOX/iCris system - see https://opendataphilly.org/datasets/philadox-property-documents/"
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: Real Estate Transfers (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5a04b8d39202605970a7457d/representationdetails/5a04b8d39202605970a74581/
- description: API Documentation for the Full Dataset
  format: API
  name: Real Estate Transfers (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#RTT_SUMMARY
- description: ''
  format: HTML
  name: Real Estate Transfers (Visualization)
  url: https://data.phila.gov/visualizations/real-estate-transfers/
- description: "Please note that this is a very large dataset and Excel will not load\
    \ all of the records. If you're only comfortable with Excel, please use either\
    \ the links for individual years, or the data visualization which allows you to\
    \ filter the dataset by your specific interests (i.e. a zip code) and then export\
    \ a custom CSV from the table at the bottom of the visualization. We provide the\
    \ CSV of All Years mostly for developers to use when coding. \r\n\r\nIf you are\
    \ comfortable with APIs, you could also use the API links to access this data.\
    \ You can learn more about how to use the API at CARTO\u2019s SQL API site and\
    \ in the CARTO guide in the section on making calls to the API."
  format: CSV
  name: Real Estate Transfers - All Years (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary.csv.gz
- description: ''
  format: GDB
  name: Real Estate Transfers - All Years (FGDB)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary.gdb.zip
- description: ''
  format: GeoJSON
  name: Real Estate Transfers - All Years (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary.geojson.gz
- description: ''
  format: CSV
  group: '2026'
  name: Real Estate Transfers - 2026 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2026.csv.gz
- description: ''
  format: SHP
  group: '2026'
  name: Real Estate Transfers - 2026 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2026-01-01' AND display_date < '2027-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2026'
  name: Real Estate Transfers - 2026 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2026/real_estate_transfers.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2026'
  name: Real Estate Transfers - 2026 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/real_estate_transfers.pmtiles
- description: ''
  format: CSV
  group: '2025'
  name: Real Estate Transfers - 2025 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2025.csv.gz
- description: ''
  format: SHP
  group: '2025'
  name: Real Estate Transfers - 2025 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2025-01-01' AND display_date < '2026-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2025'
  name: Real Estate Transfers - 2025 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2025/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2024'
  name: Real Estate Transfers - 2024 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2024.csv.gz
- description: ''
  format: SHP
  group: '2024'
  name: Real Estate Transfers - 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2024-01-01' AND display_date < '2025-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2024'
  name: Real Estate Transfers - 2024 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2024/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2023'
  name: Real Estate Transfers - 2023 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2023.csv.gz
- description: ''
  format: SHP
  group: '2023'
  name: Real Estate Transfers - 2023 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2023-01-01' AND display_date < '2024-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2023'
  name: Real Estate Transfers - 2023 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2023/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2022'
  name: Real Estate Transfers - 2022 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2022.csv.gz
- description: ''
  format: SHP
  group: '2022'
  name: Real Estate Transfers - 2022 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2022-01-01' AND display_date < '2023-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2022'
  name: Real Estate Transfers - 2022 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2022/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2021'
  name: Real Estate Transfers - 2021 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2021.csv.gz
- description: ''
  format: SHP
  group: '2021'
  name: Real Estate Transfers - 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2021-01-01' AND display_date < '2022-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2021'
  name: Real Estate Transfers - 2021 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2021/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2020'
  name: Real Estate Transfers - 2020 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2020.csv.gz
- description: ''
  format: SHP
  group: '2020'
  name: Real Estate Transfers - 2020 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2020-01-01' AND display_date < '2021-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2020'
  name: Real Estate Transfers - 2020 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2020/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2019'
  name: Real Estate Transfers - 2019 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2019.csv.gz
- description: ''
  format: SHP
  group: '2019'
  name: Real Estate Transfers - 2019 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2019-01-01' AND display_date < '2020-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019'
  name: Real Estate Transfers - 2019 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2019/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2018'
  name: Real Estate Transfers - 2018 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2018.csv.gz
- description: ''
  format: SHP
  group: '2018'
  name: Real Estate Transfers - 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2018-01-01' AND display_date < '2019-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: Real Estate Transfers - 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2018/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2017'
  name: Real Estate Transfers - 2017 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2017.csv.gz
- description: ''
  format: SHP
  group: '2017'
  name: Real Estate Transfers - 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2017-01-01' AND display_date < '2018-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: Real Estate Transfers - 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2017/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2016'
  name: Real Estate Transfers - 2016 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2016.csv.gz
- description: ''
  format: SHP
  group: '2016'
  name: Real Estate Transfers - 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2016-01-01' AND display_date < '2017-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: Real Estate Transfers - 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2016/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2015'
  name: Real Estate Transfers - 2015 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2015.csv.gz
- description: ''
  format: SHP
  group: '2015'
  name: Real Estate Transfers - 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2015-01-01' AND display_date < '2016-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2015'
  name: Real Estate Transfers - 2015 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2015/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2014'
  name: Real Estate Transfers - 2014 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2014.csv.gz
- description: ''
  format: SHP
  group: '2014'
  name: Real Estate Transfers - 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2014-01-01' AND display_date < '2015-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: Real Estate Transfers - 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2014/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2013'
  name: Real Estate Transfers - 2013 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2013.csv.gz
- description: ''
  format: SHP
  group: '2013'
  name: Real Estate Transfers - 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2013-01-01' AND display_date < '2014-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2013'
  name: Real Estate Transfers - 2013 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2013/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2012'
  name: Real Estate Transfers - 2012 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2012.csv.gz
- description: ''
  format: SHP
  group: '2012'
  name: Real Estate Transfers - 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2012-01-01' AND display_date < '2013-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2012'
  name: Real Estate Transfers - 2012 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2012/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2011'
  name: Real Estate Transfers - 2011 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2011.csv.gz
- description: ''
  format: SHP
  group: '2011'
  name: Real Estate Transfers - 2011 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2011-01-01' AND display_date < '2012-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2011'
  name: Real Estate Transfers - 2011 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2011/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2010'
  name: Real Estate Transfers - 2010 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2010.csv.gz
- description: ''
  format: SHP
  group: '2010'
  name: Real Estate Transfers - 2010 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2010-01-01' AND display_date < '2011-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2010'
  name: Real Estate Transfers - 2010 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2010/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2009'
  name: Real Estate Transfers - 2009 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2009.csv.gz
- description: ''
  format: SHP
  group: '2009'
  name: Real Estate Transfers - 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2009-01-01' AND display_date < '2010-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2009'
  name: Real Estate Transfers - 2009 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2009/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2008'
  name: Real Estate Transfers - 2008 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2008.csv.gz
- description: ''
  format: SHP
  group: '2008'
  name: Real Estate Transfers - 2008 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2008-01-01' AND display_date < '2009-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2008'
  name: Real Estate Transfers - 2008 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2008/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2007'
  name: Real Estate Transfers - 2007 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2007.csv.gz
- description: ''
  format: SHP
  group: '2007'
  name: Real Estate Transfers - 2007 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2007-01-01' AND display_date < '2008-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2007'
  name: Real Estate Transfers - 2007 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2007/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2006'
  name: Real Estate Transfers - 2006 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2006.csv.gz
- description: ''
  format: SHP
  group: '2006'
  name: Real Estate Transfers - 2006 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2006-01-01' AND display_date < '2007-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2006'
  name: Real Estate Transfers - 2006 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2006/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2005'
  name: Real Estate Transfers - 2005 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2005.csv.gz
- description: ''
  format: SHP
  group: '2005'
  name: Real Estate Transfers - 2005 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2005-01-01' AND display_date < '2006-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2005'
  name: Real Estate Transfers - 2005 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2005/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2004'
  name: Real Estate Transfers - 2004 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2004.csv.gz
- description: ''
  format: SHP
  group: '2004'
  name: Real Estate Transfers - 2004 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2004-01-01' AND display_date < '2005-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2004'
  name: Real Estate Transfers - 2004 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2004/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2003'
  name: Real Estate Transfers - 2003 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2003.csv.gz
- description: ''
  format: SHP
  group: '2003'
  name: Real Estate Transfers - 2003 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2003-01-01' AND display_date < '2004-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2003'
  name: Real Estate Transfers - 2003 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2003/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2002'
  name: Real Estate Transfers - 2002 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2002.csv.gz
- description: ''
  format: SHP
  group: '2002'
  name: Real Estate Transfers - 2002 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2002-01-01' AND display_date < '2003-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2002'
  name: Real Estate Transfers - 2002 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2002/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2001'
  name: Real Estate Transfers - 2001 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2001.csv.gz
- description: ''
  format: SHP
  group: '2001'
  name: Real Estate Transfers - 2001 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2001-01-01' AND display_date < '2002-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2001'
  name: Real Estate Transfers - 2001 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2001/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '2000'
  name: Real Estate Transfers - 2000 (CSV)
  url: https://opendata-downloads.citygeo.phila.city/rtt_summary_2000.csv.gz
- description: ''
  format: SHP
  group: '2000'
  name: Real Estate Transfers - 2000 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date >= '2000-01-01' AND display_date < '2001-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2000'
  name: Real Estate Transfers - 2000 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=2000/real_estate_transfers.parquet
- description: ''
  format: CSV
  group: '1999 and before'
  name: Real Estate Transfers - 1999 and before (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM RTT_SUMMARY WHERE display_date
    < '2000-01-01'
- description: ''
  format: SHP
  group: '1999 and before'
  name: Real Estate Transfers - 1999 and before (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=RTT_SUMMARY&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM RTT_SUMMARY WHERE display_date < '2000-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1999 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1999/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1998 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1998/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1997 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1997/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1996 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1996/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1995 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1995/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1994 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1994/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1993 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1993/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1992 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1992/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1991 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1991/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1990 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1990/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1989 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1989/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1988 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1988/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1987 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1987/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1986 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1986/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1985 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1985/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1984 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1984/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1983 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1983/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1982 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1982/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1981 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1981/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1980 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1980/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1979 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1979/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1978 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1978/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1977 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1977/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1976 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1976/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1975 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1975/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '1999 and before'
  name: Real Estate Transfers - 1974 and before (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=1974/real_estate_transfers.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'No year'
  name: Real Estate Transfers - No year (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/real_estate_transfers/year=__HIVE_DEFAULT_PARTITION__/real_estate_transfers.parquet
schema: philadelphia
source: ''
tags:
- Department of Records
- visualization
time_period: null
title: Real Estate Transfers
usage: null
---
