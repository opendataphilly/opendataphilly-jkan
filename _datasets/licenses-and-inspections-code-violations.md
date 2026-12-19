---
area_of_interest: 'City of Philadelphia'
category:
- Public Safety
- Real Estate / Land Records
created: null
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
  name: L&I Violations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e99bab227c80700158695b0/
- description: ''
  format: HTML
  name: L&I Violations (Visualization)
  url: https://data.phila.gov/visualizations/li-violations/
- description: ''
  format: API
  name: L&I Violations (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#violations
- description: ''
  format: CSV
  group: 'Violations 2026'
  name: L&I Violations - 2026 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2026-01-01' AND violationdate < '2027-01-01'
- description: ''
  format: SHP
  group: 'Violations 2026'
  name: L&I Violations - 2026 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2026-01-01' AND violationdate < '2027-01-01'
- description: ''
  format: CSV
  group: 'Violations 2025'
  name: L&I Violations - 2025 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2025-01-01' AND violationdate < '2026-01-01'
- description: ''
  format: SHP
  group: 'Violations 2025'
  name: L&I Violations - 2025 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2025-01-01' AND violationdate < '2026-01-01'
- description: ''
  format: CSV
  group: 'Violations 2024'
  name: L&I Violations - 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2024-01-01' AND violationdate < '2025-01-01'
- description: ''
  format: SHP
  group: 'Violations 2024'
  name: L&I Violations - 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2024-01-01' AND violationdate < '2025-01-01'
- description: ''
  format: CSV
  group: 'Violations 2023'
  name: L&I Violations - 2023 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2023-01-01' AND violationdate < '2024-01-01'
- description: ''
  format: SHP
  group: 'Violations 2023'
  name: L&I Violations - 2023 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2023-01-01' AND violationdate < '2024-01-01'
- description: ''
  format: CSV
  group: 'Violations 2022'
  name: L&I Violations - 2022 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2022-01-01' AND violationdate < '2023-01-01'
- description: ''
  format: SHP
  group: 'Violations 2022'
  name: L&I Violations - 2022 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2022-01-01' AND violationdate < '2023-01-01'
- description: ''
  format: CSV
  group: 'Violations 2021'
  name: L&I Violations - 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2021-01-01' AND violationdate < '2022-01-01'
- description: ''
  format: SHP
  group: 'Violations 2021'
  name: L&I Violations - 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2021-01-01' AND violationdate < '2022-01-01'
- description: ''
  format: CSV
  group: 'Violations 2020'
  name: L&I Violations - 2020 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2020-01-01' AND violationdate < '2021-01-01'
- description: ''
  format: SHP
  group: 'Violations 2020'
  name: L&I Violations - 2020 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2020-01-01' AND violationdate < '2021-01-01'
- description: ''
  format: CSV
  group: 'Violations 2019'
  name: L&I Violations - 2019 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2019-01-01' AND violationdate < '2020-01-01'
- description: ''
  format: SHP
  group: 'Violations 2019'
  name: L&I Violations - 2019 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2019-01-01' AND violationdate < '2020-01-01'
- description: ''
  format: CSV
  group: 'Violations 2018'
  name: L&I Violations - 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2018-01-01' AND violationdate < '2019-01-01'
- description: ''
  format: SHP
  group: 'Violations 2018'
  name: L&I Violations - 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2018-01-01' AND violationdate < '2019-01-01'
- description: ''
  format: CSV
  group: 'Violations 2017'
  name: L&I Violations - 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2017-01-01' AND violationdate < '2018-01-01'
- description: ''
  format: SHP
  group: 'Violations 2017'
  name: L&I Violations - 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2017-01-01' AND violationdate < '2018-01-01'
- description: ''
  format: CSV
  group: 'Violations 2016'
  name: L&I Violations - 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2016-01-01' AND violationdate < '2017-01-01'
- description: ''
  format: SHP
  group: 'Violations 2016'
  name: L&I Violations - 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2016-01-01' AND violationdate < '2017-01-01'
- description: ''
  format: CSV
  group: 'Violations 2015'
  name: L&I Violations - 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2015-01-01' AND violationdate < '2016-01-01'
- description: ''
  format: SHP
  group: 'Violations 2015'
  name: L&I Violations - 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2015-01-01' AND violationdate < '2016-01-01'
- description: ''
  format: CSV
  group: 'Violations 2014'
  name: L&I Violations - 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2014-01-01' AND violationdate < '2015-01-01'
- description: ''
  format: SHP
  group: 'Violations 2014'
  name: L&I Violations - 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2014-01-01' AND violationdate < '2015-01-01'
- description: ''
  format: CSV
  group: 'Violations 2013'
  name: L&I Violations - 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2013-01-01' AND violationdate < '2014-01-01'
- description: ''
  format: SHP
  group: 'Violations 2013'
  name: L&I Violations - 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2013-01-01' AND violationdate < '2014-01-01'
- description: ''
  format: CSV
  group: 'Violations 2012'
  name: L&I Violations - 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2012-01-01' AND violationdate < '2013-01-01'
- description: ''
  format: SHP
  group: 'Violations 2012'
  name: L&I Violations - 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2012-01-01' AND violationdate < '2013-01-01'
- description: ''
  format: CSV
  group: 'Violations 2011'
  name: L&I Violations - 2011 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2011-01-01' AND violationdate < '2012-01-01'
- description: ''
  format: SHP
  group: 'Violations 2011'
  name: L&I Violations - 2011 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2011-01-01' AND violationdate < '2012-01-01'
- description: ''
  format: CSV
  group: 'Violations 2010'
  name: L&I Violations - 2010 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2010-01-01' AND violationdate < '2011-01-01'
- description: ''
  format: SHP
  group: 'Violations 2010'
  name: L&I Violations - 2010 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2010-01-01' AND violationdate < '2011-01-01'
- description: ''
  format: CSV
  group: 'Violations 2009'
  name: L&I Violations - 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2009-01-01' AND violationdate < '2010-01-01'
- description: ''
  format: SHP
  group: 'Violations 2009'
  name: L&I Violations - 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2009-01-01' AND violationdate < '2010-01-01'
- description: ''
  format: CSV
  group: 'Violations 2008'
  name: L&I Violations - 2008 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2008-01-01' AND violationdate < '2009-01-01'
- description: ''
  format: SHP
  group: 'Violations 2008'
  name: L&I Violations - 2008 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2008-01-01' AND violationdate < '2009-01-01'
- description: ''
  format: CSV
  group: 'Violations 2007'
  name: L&I Violations - 2007 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate
    >= '2007-01-01' AND violationdate < '2008-01-01'
- description: ''
  format: SHP
  group: 'Violations 2007'
  name: L&I Violations - 2007 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM violations WHERE violationdate >= '2007-01-01' AND violationdate < '2008-01-01'
- description: ''
  format: HTML
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98b247c4d4770015ca69f7/
- description: ''
  format: HTML
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (Visualization)
  url: https://data.phila.gov/visualizations/li-unsafe/
- description: ''
  format: CSV
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+unsafe&filename=unsafe&format=csv&skipfields=cartodb_id
- description: ''
  format: SHP
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  group: 'Unsafe Buildings'
  name: L&I Unsafe Buildings (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#unsafe
- description: ''
  format: HTML
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98add33441510015135305/
- description: ''
  format: HTML
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous (Visualization)
  url: https://data.phila.gov/visualizations/li-imminently-dangerous/
- description: ''
  format: CSV
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+imm_dang&filename=imm_dang&format=csv&skipfields=cartodb_id
- description: ''
  format: SHP
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=shp&skipfields=cartodb_id
- description: ''
  format: GeoJSON
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=geojson&skipfields=cartodb_id
- description: ''
  format: API
  group: 'Imminently Dangerous Buildings'
  name: L&I Imminently Dangerous Buildings (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#imm_dang
- description: ''
  format: HTML
  group: 'Violation Definitions'
  name: L&I Violation Definition (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60f6cc83d3d51d00211c2c5e/
- description: ''
  format: CSV
  group: 'Violation Definitions'
  name: L&I Violation Definition (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/d9753daaefcb47cebabbfb9f9f344a91_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: API
  group: 'Violation Definitions'
  name: L&I Violation Definition (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/VIOLATION_DEFINITION/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  group: 'Contractor Violations'
  name: L&I Contractor Violations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60a56925ef206f001ed69179/
- description: ''
  format: CSV
  group: 'Contractor Violations'
  name: L&I Contractor Violations (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/dbc8c4b06d3c40aab87d48a5fcdafc58_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: API
  group: 'Contractor Violations'
  name: L&I Contractor Violations (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/CONTRACTOR_VIOLATIONS/FeatureServer/0/query?outFields=*&where=1%3D1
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
