---
area_of_interest: 'City of Philadelphia'
category: 
- Planning / Zoning
- Real Estate / Land Records
- Environment
created: '2016-09-22'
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
metadata_modified: 2026-12-17
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: L&I Complaints (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543ca6d5c4ae4cd66d3ff52/representationdetails/5e5d50e0fbc9650019b56025/
- description: ''
  format: HTML
  name: L&I Complaints (Visualization)
  url: https://data.phila.gov/visualizations/li-complaints/
- description: ''
  format: API
  name: L&I Complaints (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#complaints
- description: ''
  format: CSV
  group: '2026'
  name: L&I Complaints - 2026 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2026-01-01'+AND+complaintdate<'2027-01-01'
- description: ''
  format: SHP
  group: '2026'
  name: L&I Complaints - 2026 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2026-01-01'+AND+complaintdate<'2027-01-01'
- description: ''
  format: GeoJSON
  group: '2026'
  name: L&I Complaints - 2026 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2026-01-01'+AND+complaintdate<'2027-01-01'
- description: ''
  format: CSV
  group: '2025'
  name: L&I Complaints - 2025 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2025-01-01'+AND+complaintdate<'2026-01-01'
- description: ''
  format: SHP
  group: '2025'
  name: L&I Complaints - 2025 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2025-01-01'+AND+complaintdate<'2026-01-01'
- description: ''
  format: GeoJSON
  group: '2025'
  name: L&I Complaints - 2025 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2025-01-01'+AND+complaintdate<'2026-01-01'
- description: ''
  format: CSV
  group: '2024'
  name: L&I Complaints - 2024 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2024-01-01'+AND+complaintdate<'2025-01-01'
- description: ''
  format: SHP
  group: '2024'
  name: L&I Complaints - 2024 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2024-01-01'+AND+complaintdate<'2025-01-01'
- description: ''
  format: GeoJSON
  group: '2024'
  name: L&I Complaints - 2024 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2024-01-01'+AND+complaintdate<'2025-01-01'
- description: ''
  format: CSV
  group: '2023'
  name: L&I Complaints - 2023 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2023-01-01'+AND+complaintdate<'2024-01-01'
- description: ''
  format: SHP
  group: '2023'
  name: L&I Complaints - 2023 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2023-01-01'+AND+complaintdate<'2024-01-01'
- description: ''
  format: GeoJSON
  group: '2023'
  name: L&I Complaints - 2023 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2023-01-01'+AND+complaintdate<'2024-01-01'
- description: ''
  format: CSV
  group: '2022'
  name: L&I Complaints - 2022 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2022-01-01'+AND+complaintdate<'2023-01-01'
- description: ''
  format: SHP
  group: '2022'
  name: L&I Complaints - 2022 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2022-01-01'+AND+complaintdate<'2023-01-01'
- description: ''
  format: GeoJSON
  group: '2022'
  name: L&I Complaints - 2022 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2022-01-01'+AND+complaintdate<'2023-01-01'
- description: ''
  format: CSV
  group: '2021'
  name: L&I Complaints - 2021 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2021-01-01'+AND+complaintdate<'2022-01-01'
- description: ''
  format: SHP
  group: '2021'
  name: L&I Complaints - 2021 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2021-01-01'+AND+complaintdate<'2022-01-01'
- description: ''
  format: GeoJSON
  group: '2021'
  name: L&I Complaints - 2021 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2021-01-01'+AND+complaintdate<'2022-01-01'
- description: ''
  format: CSV
  group: '2020'
  name: L&I Complaints - 2020 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2020-01-01'+AND+complaintdate<'2021-01-01'
- description: ''
  format: SHP
  group: '2020'
  name: L&I Complaints - 2020 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2020-01-01'+AND+complaintdate<'2021-01-01'
- description: ''
  format: GeoJSON
  group: '2020'
  name: L&I Complaints - 2020 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2020-01-01'+AND+complaintdate<'2021-01-01'
- description: ''
  format: CSV
  group: '2019'
  name: L&I Complaints - 2019 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2019-01-01'+AND+complaintdate<'2020-01-01'
- description: ''
  format: SHP
  group: '2019'
  name: L&I Complaints - 2019 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2019-01-01'+AND+complaintdate<'2020-01-01'
- description: ''
  format: GeoJSON
  group: '2019'
  name: L&I Complaints - 2019 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2019-01-01'+AND+complaintdate<'2020-01-01'
- description: ''
  format: CSV
  group: '2018'
  name: L&I Complaints - 2018 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2018-01-01'+AND+complaintdate<'2019-01-01'
- description: ''
  format: SHP
  group: '2018'
  name: L&I Complaints - 2018 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2018-01-01'+AND+complaintdate<'2019-01-01'
- description: ''
  format: GeoJSON
  group: '2018'
  name: L&I Complaints - 2018 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2018-01-01'+AND+complaintdate<'2019-01-01'
- description: ''
  format: CSV
  group: '2017'
  name: L&I Complaints - 2017 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2017-01-01'+AND+complaintdate<'2018-01-01'
- description: ''
  format: SHP
  group: '2017'
  name: L&I Complaints - 2017 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2017-01-01'+AND+complaintdate<'2018-01-01'
- description: ''
  format: GeoJSON
  group: '2017'
  name: L&I Complaints - 2017 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2017-01-01'+AND+complaintdate<'2018-01-01'
- description: ''
  format: CSV
  group: '2016'
  name: L&I Complaints - 2016 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2016-01-01'+AND+complaintdate<'2017-01-01'
- description: ''
  format: SHP
  group: '2016'
  name: L&I Complaints - 2016 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2016-01-01'+AND+complaintdate<'2017-01-01'
- description: ''
  format: GeoJSON
  group: '2016'
  name: L&I Complaints - 2016 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2016-01-01'+AND+complaintdate<'2017-01-01'
- description: ''
  format: CSV
  group: '2015'
  name: L&I Complaints - 2015 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2015-01-01'+AND+complaintdate<'2016-01-01'
- description: ''
  format: SHP
  group: '2015'
  name: L&I Complaints - 2015 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2015-01-01'+AND+complaintdate<'2016-01-01'
- description: ''
  format: GeoJSON
  group: '2015'
  name: L&I Complaints - 2015 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2015-01-01'+AND+complaintdate<'2016-01-01'
- description: ''
  format: CSV
  group: '2014'
  name: L&I Complaints - 2014 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2014-01-01'+AND+complaintdate<'2015-01-01'
- description: ''
  format: SHP
  group: '2014'
  name: L&I Complaints - 2014 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2014-01-01'+AND+complaintdate<'2015-01-01'
- description: ''
  format: GeoJSON
  group: '2014'
  name: L&I Complaints - 2014 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2014-01-01'+AND+complaintdate<'2015-01-01'
- description: ''
  format: CSV
  group: '2013'
  name: L&I Complaints - 2013 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2013-01-01'+AND+complaintdate<'2014-01-01'
- description: ''
  format: SHP
  group: '2013'
  name: L&I Complaints - 2013 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2013-01-01'+AND+complaintdate<'2014-01-01'
- description: ''
  format: GeoJSON
  group: '2013'
  name: L&I Complaints - 2013 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2013-01-01'+AND+complaintdate<'2014-01-01'
- description: ''
  format: CSV
  group: '2012'
  name: L&I Complaints - 2012 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2012-01-01'+AND+complaintdate<'2013-01-01'
- description: ''
  format: SHP
  group: '2012'
  name: L&I Complaints - 2012 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2012-01-01'+AND+complaintdate<'2013-01-01'
- description: ''
  format: GeoJSON
  group: '2012'
  name: L&I Complaints - 2012 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2012-01-01'+AND+complaintdate<'2013-01-01'
- description: ''
  format: CSV
  group: '2011'
  name: L&I Complaints - 2011 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2011-01-01'+AND+complaintdate<'2012-01-01'
- description: ''
  format: SHP
  group: '2011'
  name: L&I Complaints - 2011 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2011-01-01'+AND+complaintdate<'2012-01-01'
- description: ''
  format: GeoJSON
  group: '2011'
  name: L&I Complaints - 2011 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2011-01-01'+AND+complaintdate<'2012-01-01'
- description: ''
  format: CSV
  group: '2010'
  name: L&I Complaints - 2010 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2010-01-01'+AND+complaintdate<'2011-01-01'
- description: ''
  format: SHP
  group: '2010'
  name: L&I Complaints - 2010 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2010-01-01'+AND+complaintdate<'2011-01-01'
- description: ''
  format: GeoJSON
  group: '2010'
  name: L&I Complaints - 2010 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2010-01-01'+AND+complaintdate<'2011-01-01'
- description: ''
  format: CSV
  group: '2009'
  name: L&I Complaints - 2009 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2009-01-01'+AND+complaintdate<'2010-01-01'
- description: ''
  format: SHP
  group: '2009'
  name: L&I Complaints - 2009 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2009-01-01'+AND+complaintdate<'2010-01-01'
- description: ''
  format: GeoJSON
  group: '2009'
  name: L&I Complaints - 2009 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2009-01-01'+AND+complaintdate<'2010-01-01'
- description: ''
  format: CSV
  group: '2008'
  name: L&I Complaints - 2008 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2008-01-01'+AND+complaintdate<'2009-01-01'
- description: ''
  format: SHP
  group: '2008'
  name: L&I Complaints - 2008 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2008-01-01'+AND+complaintdate<'2009-01-01'
- description: ''
  format: GeoJSON
  group: '2008'
  name: L&I Complaints - 2008 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2008-01-01'+AND+complaintdate<'2009-01-01'
- description: ''
  format: CSV
  group: '2007'
  name: L&I Complaints - 2007 (CSV)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+complaints+WHERE+complaintdate>='2007-01-01'+AND+complaintdate<'2008-01-01'
- description: ''
  format: SHP
  group: '2007'
  name: L&I Complaints - 2007 (SHP)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2007-01-01'+AND+complaintdate<'2008-01-01'
- description: ''
  format: GeoJSON
  group: '2007'
  name: L&I Complaints - 2007 (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?&filename=complaints&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+complaints+WHERE+complaintdate>='2007-01-01'+AND+complaintdate<'2008-01-01'
schema: philadelphia
source: ''
tags:
- Department of Licenses and Inspections
- Visualization
time_period: null
title: Licenses and Inspections Complaints
usage: null
---
