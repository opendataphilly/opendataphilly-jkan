---
area_of_interest: City of Philadelphia
category:
- Planning / Zoning
- Real Estate / Land Records
created: '2016-09-22'
license: City of Philadelphia License
maintainer: ligisteam@phila.gov
maintainer_email: LIGISTEAM@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "All investigations completed on a property with property maintenance violations\
  \ by an inspector of the Department of Licenses & Inspections.\r\n\r\n**Please note\
  \ that this is a very large dataset. To see all investigations, download all datasets\
  \ for all years.** \r\n\r\n**If you are comfortable with APIs, you can also use\
  \ the API links to access this data. You can learn more about how to use the API\
  \ at Carto\u2019s SQL API site and in the Carto guide in the section on making calls\
  \ to the API.**"
metadata_modified: 2026-12-22
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: 'L&I Case investigations (Metadata) '
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca785c4ae4cd66d3ff80/representationdetails/5e986970b2c39b001522fb9d/
- description: ''
  format: HTML
  name: L&I Inspections (Visualization)
  url: https://data.phila.gov/visualizations/li-inspections/
- description: ''
  format: API
  name: L&I Case investigations (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#case_investigations
- description: ''
  format: CSV
  group: '2019 to present'
  name: L&I Case investigations - 2019 to present (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2019-01-01'
- description: ''
  format: SHP
  group: '2019 to present'
  name: L&I Case investigations - 2019 to present (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2019-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2026 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2026/li_case_investigations.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2026 (PMTiles)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/li_case_investigations.pmtiles
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2025 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2025/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2024 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2024/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2023 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2023/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2022 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2022/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2021 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2021/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2020 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2020/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019 to present'
  name: 'Licenses and Inspections: Case Investigations - 2019 (GeoParquet)'
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2019/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2018'
  name: L&I Case investigations - 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2018-01-01' AND investigationcompleted < '2019-01-01'
- description: ''
  format: SHP
  group: '2018'
  name: L&I Case investigations - 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2018-01-01' AND investigationcompleted
    < '2019-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: L&I Case investigations - 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2018/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2017'
  name: L&I Case investigations - 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2017-01-01' AND investigationcompleted < '2018-01-01'
- description: ''
  format: SHP
  group: '2017'
  name: L&I Case investigations - 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2017-01-01' AND investigationcompleted
    < '2018-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: L&I Case investigations - 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2017/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2016'
  name: L&I Case investigations - 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2016-01-01' AND investigationcompleted < '2017-01-01'
- description: ''
  format: SHP
  group: '2016'
  name: L&I Case investigations - 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2016-01-01' AND investigationcompleted
    < '2017-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: L&I Case investigations - 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2016/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2015'
  name: L&I Case investigations - 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2015-01-01' AND investigationcompleted < '2016-01-01'
- description: ''
  format: SHP
  group: '2015'
  name: L&I Case investigations - 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2015-01-01' AND investigationcompleted
    < '2016-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2015'
  name: L&I Case investigations - 2015 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2015/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2014'
  name: L&I Case investigations - 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2014-01-01' AND investigationcompleted < '2015-01-01'
- description: ''
  format: SHP
  group: '2014'
  name: L&I Case investigations - 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2014-01-01' AND investigationcompleted
    < '2015-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: L&I Case investigations - 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2014/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2013'
  name: L&I Case investigations - 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2013-01-01' AND investigationcompleted < '2014-01-01'
- description: ''
  format: SHP
  group: '2013'
  name: L&I Case investigations - 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2013-01-01' AND investigationcompleted
    < '2014-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2013'
  name: L&I Case investigations - 2013 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2013/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2012'
  name: L&I Case investigations - 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2012-01-01' AND investigationcompleted < '2013-01-01'
- description: ''
  format: SHP
  group: '2012'
  name: L&I Case investigations - 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2012-01-01' AND investigationcompleted
    < '2013-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2012'
  name: L&I Case investigations - 2012 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2012/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2011'
  name: L&I Case investigations - 2011 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2011-01-01' AND investigationcompleted < '2012-01-01'
- description: ''
  format: SHP
  group: '2011'
  name: L&I Case investigations - 2011 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2011-01-01' AND investigationcompleted
    < '2012-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2011'
  name: L&I Case investigations - 2011 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2011/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2010'
  name: L&I Case investigations - 2010 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2010-01-01' AND investigationcompleted < '2011-01-01'
- description: ''
  format: SHP
  group: '2010'
  name: L&I Case investigations - 2010 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2010-01-01' AND investigationcompleted
    < '2011-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2010'
  name: L&I Case investigations - 2010 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2010/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2009'
  name: L&I Case investigations - 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2009-01-01' AND investigationcompleted < '2010-01-01'
- description: ''
  format: SHP
  group: '2009'
  name: L&I Case investigations - 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2009-01-01' AND investigationcompleted
    < '2010-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2009'
  name: L&I Case investigations - 2009 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2009/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2008'
  name: L&I Case investigations - 2008 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2008-01-01' AND investigationcompleted < '2009-01-01'
- description: ''
  format: SHP
  group: '2008'
  name: L&I Case investigations - 2008 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2008-01-01' AND investigationcompleted
    < '2009-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2008'
  name: L&I Case investigations - 2008 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2008/li_case_investigations.parquet
- description: ''
  format: CSV
  group: '2007'
  name: L&I Case investigations - 2007 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted >= '2007-01-01' AND investigationcompleted < '2008-01-01'
- description: ''
  format: SHP
  group: '2007'
  name: L&I Case investigations - 2007 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted >= '2007-01-01' AND investigationcompleted
    < '2008-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2007'
  name: L&I Case investigations - 2007 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2007/li_case_investigations.parquet
- description: ''
  format: CSV
  group: 'before 2007'
  name: L&I Case investigations - before 2007 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM case_investigations WHERE
    investigationcompleted < '2007-01-01'
- description: ''
  format: SHP
  group: 'before 2007'
  name: L&I Case investigations - before 2007 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=case_investigations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM case_investigations WHERE investigationcompleted < '2007-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2006 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2006/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2005 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2005/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2004 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2004/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2003 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2003/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2002 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2002/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2001 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2001/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 2000 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2000/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1999 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1999/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1998 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1998/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1997 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1997/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1995 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1995/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1994 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1994/li_case_investigations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'before 2007'
  name: L&I Case investigations - before 1933 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=1933/li_case_investigations.parquet
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
- Visualization
time_period: null
title: 'Licenses and Inspections: Case Investigations'
usage: null
---
