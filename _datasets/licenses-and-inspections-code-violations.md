---
area_of_interest: 'City of Philadelphia'
category:
- Public Safety
- Real Estate / Land Records
license: City of Philadelphia License
maintainer: LIGISTEAM@phila.gov
maintainer_email: LIGISTEAM@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Violations issued by the Department of Licenses and Inspections in reference\
  \ to the Philadelphia Building Construction and Occupancy Code.\r\n\r\n**Please\
  \ note that L&I Violations is a very large dataset. To see all violations, download\
  \ all datasets for all years.** \r\n\r\n**If you are comfortable with APIs, you\
  \ can also use the API links to access this data. You can learn more about how to\
  \ use the API at Carto\u2019s SQL API site and in the Carto guide in the section\
  \ on making calls to the API.**\r\
  \n"
metadata_modified: 2026-12-17
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: L&I Violations (Visualization)
  url: https://data.phila.gov/visualizations/li-violations/
- description: ''
  format: CSV
  name: L&I Violations - 2025 to 2027 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2025-01-01' AND violationdate < '2028-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2022 to 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2022-01-01' AND violationdate < '2025-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2019 to 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2019-01-01' AND violationdate < '2022-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2016 to 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2016-01-01' AND violationdate < '2019-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2013 to 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2013-01-01' AND violationdate < '2016-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2010 to 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2010-01-01' AND violationdate < '2013-01-01'
- description: ''
  format: CSV
  name: L&I Violations - 2007 to 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2007-01-01' AND violationdate < '2010-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2025 to 2027 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2025-01-01' AND violationdate < '2028-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2022 to 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2022-01-01' AND violationdate < '2025-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2019 to 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2019-01-01' AND violationdate < '2022-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2016 to 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2016-01-01' AND violationdate < '2019-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2013 to 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2013-01-01' AND violationdate < '2016-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2010 to 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2010-01-01' AND violationdate < '2013-01-01'
- description: ''
  format: SHP
  name: L&I Violations - 2007 to 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2007-01-01' AND violationdate < '2010-01-01'
- description: ''
  format: API
  name: L&I Violations (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#violations
- description: ''
  format: HTML
  name: L&I Violations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e99bab227c80700158695b0/
- description: ''
  format: HTML
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (Visualization)
  url: https://data.phila.gov/visualizations/li-unsafe/
- description: ''
  format: CSV
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+unsafe&filename=unsafe&format=csv&skipfields=cartodb_id
- description: ''
  format: SHP
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#unsafe
- description: ''
  format: HTML
  group: 'L&I Unsafe Buildings'
  name: L&I Unsafe Buildings (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98b247c4d4770015ca69f7/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Unsafe Buildings'
  name: Licenses and Inspections Code Violations - L&I Unsafe Buildings (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/li_unsafe.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: 'L&I Unsafe Buildings'
  name: Licenses and Inspections Code Violations - L&I Unsafe Buildings (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/li_unsafe.pmtiles
- description: ''
  format: HTML
  name: L&I Imminently Dangerous (Visualization)
  url: https://data.phila.gov/visualizations/li-imminently-dangerous/
- description: ''
  format: CSV
  group: 'L&I Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+imm_dang&filename=imm_dang&format=csv&skipfields=cartodb_id
- description: ''
  format: SHP
  group: 'L&I Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  group: 'L&I Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  group: 'L&I Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#imm_dang
- description: ''
  format: HTML
  group: 'L&I Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98add33441510015135305/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Imminently Dangerous Buildings'
  name: Licenses and Inspections Code Violations - L&I Imminently Dangerous Buildings (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_imm_dang/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_imm_dang/li_imm_dang.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: 'L&I Imminently Dangerous Buildings'
  name: Licenses and Inspections Code Violations - L&I Imminently Dangerous Buildings (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_imm_dang/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_imm_dang/li_imm_dang.pmtiles
- description: ''
  format: CSV
  name: L&I Violation Definition (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/d9753daaefcb47cebabbfb9f9f344a91_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: API
  name: L&I Violation Definition (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/VIOLATION_DEFINITION/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: L&I Violation Definition (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60f6cc83d3d51d00211c2c5e/
- description: ''
  format: CSV
  name: L&I Contractor Violations (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/dbc8c4b06d3c40aab87d48a5fcdafc58_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: API
  name: L&I Contractor Violations (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/CONTRACTOR_VIOLATIONS/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: L&I Contractor Violations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60a56925ef206f001ed69179/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2026'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2026 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2026/li_violations.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: 'L&I Code Violations - 2026'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2026 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/li_violations.pmtiles
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2025'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2025 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2025/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2024'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2024 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2024/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2023'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2023 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2023/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2022'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2022 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2022/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2021'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2021 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2021/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2020'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2020 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2020/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2019'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2019 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2019/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2018'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2018/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2017'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2017/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2016'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2016/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2015'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2015 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2015/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2014'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2014/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2013'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2013 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2013/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2012'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2012 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2012/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2011'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2011 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2011/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2010'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2010 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2010/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2009'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2009 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2009/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2008'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2008 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2008/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - 2007'
  name: Licenses and Inspections Code Violations - L&I Code Violations - 2007 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2007/li_violations.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'L&I Code Violations - No year'
  name: Licenses and Inspections Code Violations - L&I Code Violations - No year (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=__HIVE_DEFAULT_PARTITION__/li_violations.parquet
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
- code violations
- contractors
- dangerous buildings
time_period: null
title: Licenses and Inspections Code Violations
usage: null
---
