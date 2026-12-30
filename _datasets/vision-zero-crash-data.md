---
area_of_interest: City of Philadelphia
category:
- Public Safety
- Transportation
created: null
license: City of Philadelphia License
maintainer: ''
maintainer_email: yihong.hu@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Crash data from the Pennsylvania Department of Transportation (PennDOT) for crashes within the City limits that are not on any of the interstate roads. The data is restricted to a 5 year span (2013-2017) and is used for policy planning and analysis to support the Vision Zero program. For crash data across all roads and more recent years, see [Philadelphia Traffic Crashes](/datasets/crashes/)."
metadata_modified: 2026-12-29
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: Crash Data 2013-2017 Vision Zero (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543865420583086178c4eba/representationdetails/5c4114cde23cad276ca4245c/
- description: This is a subset of the annual Crash Data compiled and released by
    Penn DOT for the entire state. This data set contains only those crashes that
    occurred within the City limits and are not on any of the interstate roads. The
    data is restricted to a 5 year span (2013-2017) and is used for policy planning
    and analysis to support the Vision Zero program.
  format: CSV
  name: Crash Data 2013-2017 Vision Zero (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+crash_data_collision_crash_2013_2017_vz&filename=crash_data_collision_crash_2013_2017_vz&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: This is a subset of the annual Crash Data compiled and released by
    Penn DOT for the entire state. This data set contains only those crashes that
    occurred within the City limits and are not on any of the interstate roads. The
    data is restricted to a 5 year span (2013-2017) and is used for policy planning
    and analysis to support the Vision Zero program.
  format: SHP
  name: Crash Data 2013-2017 Vision Zero (SHP)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+crash_data_collision_crash_2013_2017_vz&filename=crash_data_collision_crash_2013_2017_vz&format=shp&skipfields=cartodb_id
- description: "This is a subset of the annual Crash Data compiled and released by\
    \ Penn DOT for the entire state. This data set contains only those crashes that\
    \ occurred within the City limits and are not on any of the interstate roads.\
    \ The data is restricted to a 5 year span (2013-2017) and is used for policy planning\
    \ and analysis to support the Vision Zero program."
  format: GeoJSON
  name: Crash Data 2013-2017 Vision Zero (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+crash_data_collision_crash_2013_2017_vz&filename=crash_data_collision_crash_2013_2017_vz&format=geojson&skipfields=cartodb_id
- description: This is a subset of the annual Crash Data compiled and released by
    Penn DOT for the entire state. This data set contains only those crashes that
    occurred within the City limits and are not on any of the interstate roads. The
    data is restricted to a 5 year span (2013-2017) and is used for policy planning
    and analysis to support the Vision Zero program.
  format: API
  name: Crash Data 2013-2017 Vision Zero (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#crash_data_collision_crash_2013_2017_vz
schema: philadelphia
source: Pennsylvania Department of Transportation (PennDOT)
tags:
- Mayors Office of Transportation and Utilities
- crashes
- Vision Zero
time_period: 2013-2017
title: Vision Zero Crash Data 2013-2017
usage: null
---
