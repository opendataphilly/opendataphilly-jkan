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
metadata_modified: 2026-12-17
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
schema: philadelphia
source: ''
tags:
- Department of Records
- visualization
time_period: null
title: Real Estate Transfers
usage: null
---
