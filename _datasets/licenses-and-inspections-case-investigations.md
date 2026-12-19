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
metadata_modified: 2026-12-17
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
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
- Visualization
time_period: null
title: 'Licenses and Inspections: Case Investigations'
usage: null
---
