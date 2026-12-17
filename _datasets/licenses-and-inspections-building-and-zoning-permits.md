---
area_of_interest: 'City of Philadelphia'
category: 
- Planning / Zoning
- Real Estate / Land Records
license: City of Philadelphia License
maintainer: LIGISTEAM@phila.gov
maintainer_email: LIGISTEAM@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "The Department of Licenses & Inspections reviews construction plans and conducts\
  \ building inspections to ensure the safety of the workers and the public. \r\n\r\
  \n[Zoning permits](https://business.phila.gov/zoning-basics/) are issued to authorize\
  \ new construction or additions to a building or to authorize the change of use\
  \ in a building or ground.  \r\n\r\n[Building permits](https://www.phila.gov/services/permits-violations-licenses/build-rent-or-sell-a-property/get-a-building-permit/)\
  \ are required before the start of a specific construction activity to enlarge,\
  \ repair, change, add to or demolish a structure, and to install equipment or systems\
  \ in a structure.  Depending on the scale or type of construction activity, it may\
  \ need to be first authorized via a zoning permit. Permit contractors are also available as a dataset. Plumbing and electrical permits,\
  \ among others, may also be required for new or existing buildings.\r\n\r\n**Please\
  \ note that this is a very large dataset.** \r\n\r\n**If you are comfortable with APIs, you can also use\
  \ the API links to access this data. You can learn more about how to use the API\
  \ at Carto\u2019s SQL API site and in the Carto guide in the section on making calls\
  \ to the API.**"
metadata_modified: 2026-12-17
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: L&I Building & Zoning Permits (Visualization)
  url: https://data.phila.gov/visualizations/li-building-permits/
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2025 to 2027 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2022 to 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2019 to 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2016 to 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2013 to 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2010 to 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'
- description: ''
  format: CSV
  name: L&I Building & Zoning Permits - 2007 to 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2025 to 2027 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2022 to 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2019 to 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2016 to 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2013 to 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2010 to 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'
- description: ''
  format: SHP
  name: L&I Building & Zoning Permits - 2007 to 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2025 to 2027 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2022 to 2024 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2019 to 2021 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2016 to 2018 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2013 to 2015 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2010 to 2012 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'
- description: ''
  format: GeoJSON
  name: L&I Building & Zoning Permits - 2007 to 2009 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'
- description: ''
  format: API
  name: L&I Building & Zoning Permits - 2007 to present (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#permits
- description: ''
  format: HTML
  name: L&I Building and Zoning Permits (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543868920583086178c4f8f/representationdetails/5e9a01ac801624001585ca11/
- description: ''
  format: CSV
  name: Permit Contractors (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/f623fd49ff62452ba08f9dd34e402697_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: API
  name: Permit Contractors (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/PERMIT_CONTRACTORS/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Permit Contractors (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543868920583086178c4f8f/representationdetails/6375590d435286002131ea52/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2026'
  name: Licenses and Inspections Building and Zoning Permits - 2026 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2026/li_permits.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2026'
  name: Licenses and Inspections Building and Zoning Permits - 2026 (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/li_permits.pmtiles
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2025'
  name: Licenses and Inspections Building and Zoning Permits - 2025 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2025/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2024'
  name: Licenses and Inspections Building and Zoning Permits - 2024 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2024/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2023'
  name: Licenses and Inspections Building and Zoning Permits - 2023 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2023/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2022'
  name: Licenses and Inspections Building and Zoning Permits - 2022 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2022/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2021'
  name: Licenses and Inspections Building and Zoning Permits - 2021 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2021/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2020'
  name: Licenses and Inspections Building and Zoning Permits - 2020 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2020/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019'
  name: Licenses and Inspections Building and Zoning Permits - 2019 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2019/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: Licenses and Inspections Building and Zoning Permits - 2018 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2018/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: Licenses and Inspections Building and Zoning Permits - 2017 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2017/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: Licenses and Inspections Building and Zoning Permits - 2016 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2016/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2015'
  name: Licenses and Inspections Building and Zoning Permits - 2015 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2015/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: Licenses and Inspections Building and Zoning Permits - 2014 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2014/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2013'
  name: Licenses and Inspections Building and Zoning Permits - 2013 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2013/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2012'
  name: Licenses and Inspections Building and Zoning Permits - 2012 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2012/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2011'
  name: Licenses and Inspections Building and Zoning Permits - 2011 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2011/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2010'
  name: Licenses and Inspections Building and Zoning Permits - 2010 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2010/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2009'
  name: Licenses and Inspections Building and Zoning Permits - 2009 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2009/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2008'
  name: Licenses and Inspections Building and Zoning Permits - 2008 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2008/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2007'
  name: Licenses and Inspections Building and Zoning Permits - 2007 (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2007/li_permits.parquet
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'No year'
  name: Licenses and Inspections Building and Zoning Permits - No year (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=__HIVE_DEFAULT_PARTITION__/li_permits.parquet
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
time_period: null
title: Licenses and Inspections Building and Zoning Permits
usage: null
---
