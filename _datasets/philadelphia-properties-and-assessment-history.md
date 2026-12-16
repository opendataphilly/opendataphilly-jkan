---
area_of_interest: City of Philadelphia
category:
- Real Estate / Land Records
created: null
license: City of Philadelphia License
maintainer: maps@phila.gov
maintainer_email: opadata@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "***Some of the information in the open data files below may not yet reflect the\
  \ data used to calculate the most recent tax year’s property value. If you see missing\
  \ or incorrect info about your property, [use this form](https://phila.formstack.com/forms/property_feedback_form)\
  \ to contact OPA to report the issue.***\
  \r\n\r\nProperty characteristic and assessment history\
  \ from the Office of Property Assessment for all properties in Philadelphia. See\
  \ more information on [how OPA assesses property and their reports](https://www.phila.gov/departments/office-of-property-assessment/resources/)\
  \ on the quality of assessments. \r\n\r\n***This data updates nightly. Please ignore\
  \ the 'created by' date below - the date of August 2015 shows when this webpage,\
  \ not the data, was created.*** "
metadata_modified: 2026-12-16
modified: R/P1D
organization: City of Philadelphia
resources:
- description: ""
  format: HTML
  name: Property Data Web Site
  url: https://property.phila.gov/
- description: "***This data updates nightly. Please ignore the 'created by' date\
    \ below - that date of August 2015 shows when this webpage, not the data, was created.***\r\
    \n\r\n\r\n\r\n\r\n"
  format: HTML
  name: Properties (Visualization)
  url: https://data.phila.gov/visualizations/property-assessments/
- description: '***This data updates nightly. Please ignore the ''created by'' date
    below - the date of August 2015 shows when this webpage, not the data, was created.***'
  format: CSV
  name: Properties  (CSV)
  url: https://opendata-downloads.s3.amazonaws.com/opa_properties_public.csv
- description: '***This data updates nightly. Please ignore the ''created by'' date
    below - that date of August 2015 shows when this webpage, not the data, was created.***'
  format: GDB
  name: Properties (File Geodatabase)
  url: https://opendata-downloads.s3.amazonaws.com/opa_properties_public.gdb.zip
- description: '***This data updates nightly. Please ignore the ''created by'' date
    below - that date of August 2015 shows when this webpage, not the data, was created.***'
  format: GeoJSON
  name: Properties (GeoJSON)
  url: https://phl.carto.com/api/v2/sql?filename=opa_properties_public&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+opa_properties_public
- description: '***This data updates nightly. Please ignore the ''created by'' date
    below - that date of August 2015 shows when this webpage, not the data, was
    created.***'
  format: API
  name: Properties  (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#opa_properties_public
- description: Metadata on the property assessments dataset. ***The assessment data
    updates nightly. Please ignore the 'created by' date below - the date of August
    2015 shows when this webpage, not the data, was created.***
  format: HTML
  name: Properties (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543865f20583086178c4ee5/representationdetails/55d624fdad35c7e854cb21a4/
- description: "CAUTION: Excel will not load this full dataset of historic property\
    \ assessments, meaning it will drop many rows of data when you open it. Excel\
    \ only loads ~1.4 million records at a time. We will soon release CSVs for individual\
    \ years for people who want to see this data in Excel. This CSV link is for technologists\
    \ to use in python or other coding scripts.\r\n\r\n***This data updates nightly.\
    \ Please ignore the 'created by' date below - the date of August 2015 shows when\
    \ this webpage, not the data, was created.***\r\n\r\n"
  format: CSV
  name: Property Assessment History (CSV)
  url: https://opendata-downloads.s3.amazonaws.com/assessments.csv
- description: '***This data updates nightly. Please ignore the ''created by'' date
    below - the date of August 2015 shows when this webpage, not the data, was
    created.***'
  format: API
  name: Property Assessment History (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#assessments
- description: Metadata about the property assessment history dataset. ***The history
    data updates nightly. Please ignore the 'created by' date below - the date of
    August 2015 shows when this webpage, not the data, was created.***
  format: HTML
  name: Property Assessment History (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543865f20583086178c4ee5/representationdetails/55d62f07ee9c74144746ccfd/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Philadelphia Properties and Assessment History (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/opa_properties_public.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Philadelphia Properties and Assessment History (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/property/opa_properties_public/opa_properties_public.pmtiles
schema: philadelphia
source: ''
tags:
- Office of Property Assessment
- assessment
- properties
time_period: null
title: Philadelphia Properties and Assessment History
usage: null
---
