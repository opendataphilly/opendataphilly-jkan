+++
area_of_interest = "City of Philadelphia"
category = ["Health / Human Services"]
license = "City of Philadelphia License"
maintainer = "PublicHealthInfo@phila.gov"
maintainer_email = "PublicHealthInfo@phila.gov"
metadata_modified = "2026-12-15"
notes = """
***COVID datasets are now a snapshot in time from 2020 - December 2024. ***\r
\r
**For greatest accuracy, please use the latest dataset for all analysis and reporting as opposed to any data you downloaded prior to September 29, 2020. All datasets now reflect counts from test collection dates instead of the previously displayed result dates.  These changes will adjust, for example, the count of cases for each day. PDPH has also added 376 confirmed COVID-19 cases (positive tests) that were previously missing from the data.**\r
\r
Deidentified, aggregate datasets showing COVID deaths by date, zip, race, or age. You can [find COVID cases datasets here](https://www.opendataphilly.org/datasets/covid-tests-and-cases). To protect the confidentiality of residents, PDPH suppresses the exact data for any categories that have less than 6 counts (i.e. of cases or fatalities)."""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "covid-deaths"
source = ""
tags = ["COVID-19", "Coronavirus", "Philadelphia Department of Public Health"]
title = "COVID Deaths"

[[resources]]
description = ""
format = "CSV"
name = "COVID Deaths by Week 03/2020 - 12/2024 (CSV)"
url = "https://hub.arcgis.com/api/v3/datasets/239350d1b4894f0c979e5cede159628b_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1"

[[resources]]
format = "API"
name = "COVID Deaths by Week 03/2020 - 12/2024 (API)"
url = "https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/covid_deaths_by_week/FeatureServer/0/query?outFields=*&where=1%3D1"

[[resources]]
format = "HTML"
name = "COVID Deaths by Week 03/2020 - 12/2024 (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5eb30f62d4c4600016078aad/representationdetails/64592eca487f170028f8ed68/"

[[resources]]
format = "CSV"
name = "2020 - 2024 COVID Deaths by ZIP (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=covid_deaths_by_zip&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM covid_deaths_by_zip"

[[resources]]
description = ""
format = "SHP"
name = "2020 - 2024 COVID Deaths by ZIP (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_deaths_by_zip&filename=covid_deaths_by_zip&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "2020 - 2024 COVID Deaths by ZIP (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_deaths_by_zip&filename=covid_deaths_by_zip&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Deaths by ZIP (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_deaths_by_zip"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Deaths by ZIP (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5eb30f62d4c4600016078aad/representationdetails/5ed10dae6ab1ff00174a54c9/"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Death by Race (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=covid_deaths_by_race&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM covid_deaths_by_race"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Deaths by Race (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_deaths_by_race"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Deaths by Race (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5eb30f62d4c4600016078aad/representationdetails/5efb45f7862e1c001a29864a/"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Deaths by Age (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=covid_deaths_by_age&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM covid_deaths_by_age"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Deaths by Age (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_deaths_by_age"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Deaths by Age (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5eb30f62d4c4600016078aad/representationdetails/5ed10dcbfcaa5a001553c1d4?ref=ref%3Dview_280_search%253Dcovid%252520deaths%2526view_280_page%253D1"
+++


