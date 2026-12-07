---
area_of_interest: 'City of Philadelphia'
category: 
- Planning / Zoning
- Real Estate / Land Records
- Environment
created: '2016-09-22T14:31:12.542396'
license: City of Philadelphia License
maintainer: ligisteam@phila.gov
maintainer_email: LIGISTEAM@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Complaints that were entered via 311 or by an individual in the department.\
  \ Complaints were formerly known as 'Service Requests' in L&I's old enterprise database\
  \ called 'Hansen', which was decommissioned in March 2020.\r\n\r\nEach row in the\
  \ table represents a single 'call'. Calls are sometimes bunched into one 'Complaint'\
  \ all sharing the same unique number.\r\n\r\n\r\
  \n"
metadata_modified: '2026-12-06'
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: L&I Complaints (Visualization)
  url: https://data.phila.gov/visualizations/li-complaints
- description: ''
  format: CSV
  name: L&I Complaints - 2025 to 2027 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2025-01-01' AND complaintdate<'2028-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2022 to 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2022-01-01' AND complaintdate<'2025-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2019 to 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2019-01-01' AND complaintdate<'2022-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2016 to 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2016-01-01' AND complaintdate<'2019-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2013 to 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2013-01-01' AND complaintdate<'2016-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2010 to 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2010-01-01' AND complaintdate<'2013-01-01'
- description: ''
  format: CSV
  name: L&I Complaints - 2007 to 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE=complaintdate>='2007-01-01' AND complaintdate<'2010-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2025 to 2027 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2025-01-01' AND complaintdate<'2028-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2022 to 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2022-01-01' AND complaintdate<'2025-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2019 to 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2019-01-01' AND complaintdate<'2022-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2016 to 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2016-01-01' AND complaintdate<'2019-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2013 to 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2013-01-01' AND complaintdate<'2016-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2010 to 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2010-01-01' AND complaintdate<'2013-01-01'
- description: ''
  format: SHP
  name: L&I Complaints - 2007 to 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='1/1/2007' AND complaintdate<'2010-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2025 to 2027 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2025-01-01' AND complaintdate<'2028-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2022 to 2024 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2022-01-01' AND complaintdate<'2025-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2019 to 2021 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2019-01-01' AND complaintdate<'2022-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2016 to 2018 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2016-01-01' AND complaintdate<'2010-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2013 to 2015 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2013-01-01' AND complaintdate<'2016-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2010 to 2012 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2010-01-01' AND complaintdate<'2013-01-01'
- description: ''
  format: GeoJSON
  name: L&I Complaints - 2007 to 2009 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE=complaintdate>='2007-01-01' AND complaintdate<'2010-01-01'
- description: ''
  format: API
  name: L&I Complaints (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#complaints
- description: ''
  format: HTML
  name: L&I Complaints (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca6d5c4ae4cd66d3ff52/representationdetails/5e5d50e0fbc9650019b56025/
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
- Visualization
time_period: null
title: Licenses and Inspections Complaints
usage: null
---
