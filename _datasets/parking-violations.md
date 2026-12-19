---
area_of_interest: City of Philadelphia
category:
- Transportation
created: '2015-05-19'
license: City of Philadelphia License
maintainer: null
maintainer_email: 'jeremiah.connors@phila.gov'
maintainer_link: null
maintainer_phone: null
notes: "**Please note that this is a very large dataset. To see all violations, download\
  \ all datasets for all years.** \r\n\r\n**If you are comfortable with APIs, you\
  \ can also use the API links to access this data. You can learn more about how to\
  \ use the API at Carto\u2019s SQL API site and in the Carto guide in the section\
  \ on making calls to the API.**"
metadata_modified: 2026-12-17
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: Parking Violations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543865c20583086178c4eda/
- description: ''
  format: HTML
  name: Parking Violations (Visualization)
  url: https://data.phila.gov/visualizations/parking-violations/
- description: API Documentation for the full dataset
  format: HTML
  name: Parking Violations (API Documentation)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#parking_violations
- description: ''
  format: CSV
  group: '2018-present'
  name: Parking Violations - 2018-present (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2018-01-01'
- description: ''
  format: SHP
  group: '2018-present'
  name: Parking Violations - 2018-present (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2018-01-01'
- description: ''
  format: CSV
  group: '2017'
  name: Parking Violations - July 2017-December 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2017-07-01' AND issue_datetime
    < '2018-01-01'
- description: ''
  format: CSV
  group: '2017'
  name: Parking Violations - January 2017-June 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2017-01-01' AND issue_datetime
    < '2017-07-01'
- description: ''
  format: SHP
  group: '2017'
  name: Parking Violations - July 2017-December 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2017-07-01' AND issue_datetime
    < '2018-01-01'
- description: ''
  format: SHP
  group: '2017'
  name: Parking Violations - January 2017-June 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2017-01-01' AND issue_datetime
    < '2017-07-01'
- description: ''
  format: CSV
  group: '2016'
  name: Parking Violations - July 2016-December 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations  WHERE issue_datetime >= '2016-07-01' AND issue_datetime
    < '2017-01-01'
- description: ''
  format: CSV
  group: '2016'
  name: Parking Violations - January 2016-June 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2016-01-01' AND issue_datetime
    < '2016-07-01'
- description: ''
  format: SHP
  group: '2016'
  name: Parking Violations - July 2016-December 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2016-07-01' AND issue_datetime
    < '2017-01-01'
- description: ''
  format: SHP
  group: '2016'
  name: Parking Violations - January 2016-June 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2016-01-01' AND issue_datetime
    < '2016-07-01'
- description: ''
  format: CSV
  group: '2015'
  name: Parking Violations - July 2015-December 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2015-07-01' AND issue_datetime
    < '2016-01-01'
- description: ''
  format: CSV
  group: '2015'
  name: Parking Violations - January 2015-June 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2015-01-01' AND issue_datetime
    < '2015-07-01'
- description: ''
  format: SHP
  group: '2015'
  name: Parking Violations - July 2015-December 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2015-07-01' AND issue_datetime
    < '2016-01-01'
- description: ''
  format: SHP
  group: '2015'
  name: Parking Violations - January 2015-June 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2015-01-01' AND issue_datetime
    < '2015-07-01'
- description: ''
  format: CSV
  group: '2014'
  name: Parking Violations - July 2014-December 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2014-07-01' AND issue_datetime
    < '2015-01-01'
- description: ''
  format: CSV
  group: '2014'
  name: Parking Violations - January 2014-June 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2014-01-01' AND issue_datetime
    < '2014-07-01'
- description: ''
  format: SHP
  group: '2014'
  name: Parking Violations - July 2014-December 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2014-07-01' AND issue_datetime
    < '2015-01-01'
- description: ''
  format: SHP
  group: '2014'
  name: Parking Violations - January 2014-June 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2014-01-01' AND issue_datetime
    < '2014-07-01'
- description: ''
  format: CSV
  group: '2013'
  name: Parking Violations - July 2013-December 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2013-07-01' AND issue_datetime
    < '2014-01-01'
- description: ''
  format: CSV
  group: '2013'
  name: Parking Violations - January 2013-June 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2013-01-01' AND issue_datetime
    < '2013-07-01'
- description: ''
  format: SHP
  group: '2013'
  name: Parking Violations - July 2013-December 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2013-07-01' AND issue_datetime
    < '2014-01-01'
- description: ''
  format: SHP
  group: '2013'
  name: Parking Violations - January 2013-June 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2013-01-01' AND issue_datetime
    < '2013-07-01'
- description: ''
  format: CSV
  group: '2012'
  name: Parking Violations - July 2012-December 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2012-07-01' AND issue_datetime
    < '2013-01-01'
- description: ''
  format: CSV
  group: '2012'
  name: Parking Violations - January 2012-June 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2012-01-01' AND issue_datetime
    < '2012-07-01'
- description: ''
  format: SHP
  group: '2012'
  name: Parking Violations - July 2012-December 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2012-07-01' AND issue_datetime
    < '2013-01-01'
- description: ''
  format: SHP
  group: '2012'
  name: Parking Violations - January 2012-June 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=parking_violations&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM parking_violations WHERE issue_datetime >= '2012-01-01' AND issue_datetime
    < '2012-07-01'
schema: philadelphia
source: ''
tags:
- Bureau of Administrative Adjudication
- visualization
time_period: null
title: Parking Violations
usage: null
---
