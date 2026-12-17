+++
area_of_interest = "City of Philadelphia"
category = ["Real Estate / Land Records"]
license = "City of Philadelphia License"
maintainer = "maps@phila.gov"
maintainer_email = "opadata@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = """
***Some of the information in the open data files below may not yet reflect the data used to calculate the most recent tax year’s property value. If you see missing or incorrect info about your property, [use this form](https://phila.formstack.com/forms/property_feedback_form) to contact OPA to report the issue.***\r
\r
Property characteristic and assessment history from the Office of Property Assessment for all properties in Philadelphia. See more information on [how OPA assesses property and their reports](https://www.phila.gov/departments/office-of-property-assessment/resources/) on the quality of assessments. \r
\r
***This data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.*** """
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "philadelphia-properties-and-assessment-history"
source = ""
tags = ["Office of Property Assessment", "assessment", "properties"]
title = "Philadelphia Properties and Assessment History"

[[resources]]
description = ""
format = "HTML"
name = "Property Data Web Site"
url = "https://property.phila.gov/"

[[resources]]
description = """
***This data updates nightly. Please ignore the 'created by' date below - that date of August 2015 shows when this webpage, not the data, was created.***\r
\r
\r
\r
\r
"""
format = "HTML"
name = "Properties (Visualization)"
url = "https://data.phila.gov/visualizations/property-assessments/"

[[resources]]
description = "***This data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.***"
format = "CSV"
name = "Properties  (CSV)"
url = "https://opendata-downloads.s3.amazonaws.com/opa_properties_public.csv"

[[resources]]
description = "***This data updates nightly. Please ignore the 'created by' date below - that date of August 2015 shows when this webpage, not the data, was created.***"
format = "GDB"
name = "Properties (File Geodatabase)"
url = "https://opendata-downloads.s3.amazonaws.com/opa_properties_public.gdb.zip"

[[resources]]
description = "***This data updates nightly. Please ignore the 'created by' date below - that date of August 2015 shows when this webpage, not the data, was created.***"
format = "GeoJSON"
name = "Properties (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?filename=opa_properties_public&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+opa_properties_public"

[[resources]]
description = "***This data updates nightly. Please ignore the 'created by' date below - that date of August 2015 shows when this webpage, not the data, was created.***"
format = "API"
name = "Properties  (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#opa_properties_public"

[[resources]]
description = "Metadata on the property assessments dataset. ***The assessment data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.***"
format = "HTML"
name = "Properties (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543865f20583086178c4ee5/representationdetails/55d624fdad35c7e854cb21a4/"

[[resources]]
description = """
CAUTION: Excel will not load this full dataset of historic property assessments, meaning it will drop many rows of data when you open it. Excel only loads ~1.4 million records at a time. We will soon release CSVs for individual years for people who want to see this data in Excel. This CSV link is for technologists to use in python or other coding scripts.\r
\r
***This data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.***\r
\r
"""
format = "CSV"
name = "Property Assessment History (CSV)"
url = "https://opendata-downloads.s3.amazonaws.com/assessments.csv"

[[resources]]
description = "***This data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.***"
format = "API"
name = "Property Assessment History (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#assessments"

[[resources]]
description = "Metadata about the property assessment history dataset. ***The history data updates nightly. Please ignore the 'created by' date below - the date of August 2015 shows when this webpage, not the data, was created.***"
format = "HTML"
name = "Property Assessment History (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543865f20583086178c4ee5/representationdetails/55d62f07ee9c74144746ccfd/"
+++


