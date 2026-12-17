+++
area_of_interest = "City of Philadelphia"
category = ["Economy", "Health / Human Services"]
license = "City of Philadelphia License"
maintainer = "PublicHealthInfo@phila.gov"
maintainer_email = "PublicHealthInfo@phila.gov"
metadata_modified = "2026-12-13"
notes = """
***COVID datasets are now a snapshot in time from 2020 - December 2024.***\r
\r
**  For greatest accuracy, please use the latest dataset for all analysis and reporting as opposed to any data you downloaded prior to September 29, 2020. All datasets now reflect counts from test collection dates instead of the previously displayed result dates. To keep things clear, the field name in the COVID Outcome by Date files also changed from 'Result_Date' to 'CollectionDate.'  These changes will adjust, for example, the count of cases for each day. PDPH has also added 376 confirmed COVID-19 cases (positive tests) that were previously missing from the data.**\r
\r
Deidentified, aggregate datasets showing COVID tests by date, zip, and outcome and cases by race, age or sex.  To protect the confidentiality of residents, PDPH suppresses the exact data for any categories that have less than 6 counts (i.e. of tests or fatalities).\r
\r
"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "covid-tests-and-cases"
source = ""
tags = ["COVID-19", "Coronavirus", "Philadelphia Department of Public Health"]
title = "COVID Tests and Cases"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Tests by Outcome (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_outcome&filename=covid_cases_by_outcome&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Tests by Outcome (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_outcome"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Tests by Outcome (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5eda5c1bfcec2f0015af6656/"

[[resources]]
description = "**For greatest accuracy, please use the latest dataset for all analysis and reporting as opposed to any data you downloaded prior to September 29, 2020. All datasets now reflect counts from test collection dates instead of the previously displayed result dates. To keep things clear, the field name in the COVID Outcome by Date files also changed from 'Result_Date' to 'CollectionDate.'  These changes will adjust, for example, the count of cases for each day. PDPH has also added 376 confirmed COVID-19 cases (positive tests) that were previously missing from the data.**"
format = "CSV"
name = "2020 - 2024 COVID Tests by Date (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_date&filename=covid_cases_by_date&format=csv&skipfields=cartodb_id"

[[resources]]
description = "**For greatest accuracy, please use the latest dataset for all analysis and reporting as opposed to any data you downloaded prior to September 29, 2020. All datasets now reflect counts from test collection dates instead of the previously displayed result dates. To keep things clear, the field name in the COVID Outcome by Date files also changed from 'Result_Date' to 'CollectionDate.'  These changes will adjust, for example, the count of cases for each day. PDPH has also added 376 confirmed COVID-19 cases (positive tests) that were previously missing from the data.**"
format = "API"
name = "2020 - 2024 COVID Tests by Date (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_date"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Tests by Date (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5ea73b68890f920015c190d3/"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Tests by ZIP (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_zip&filename=covid_cases_by_zip&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "2020 - 2024 COVID Tests by ZIP (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_zip&filename=covid_cases_by_zip&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "2020 - 2024 COVID Tests by ZIP (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_zip&filename=covid_cases_by_zip&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Tests by ZIP (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_zip"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Tests by ZIP (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5ea73ae520b5b10015e10d10/"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Cases by Age (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_age&filename=covid_cases_by_age&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Cases by Age (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_age"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Cases by Age (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5ea725f6890f920015c17afc/"

[[resources]]
description = ""
format = "CSV"
name = "2020 - 2024 COVID Cases by Sex (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+covid_cases_by_sex&filename=covid_cases_by_sex&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "2020 - 2024 COVID Cases by Sex (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_sex"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Cases by Sex (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5ea73b819b544f0016339e8b/"

[[resources]]
description = "This dataset shows the total number of people by race that have tested positive for COVID. The number that have tested negative by race is not reported often enough on negative tests to include in this dataset. "
format = "CSV"
name = "2020 - 2024 COVID Cases by Race (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=covid_cases_by_race&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM covid_cases_by_race"

[[resources]]
description = "This dataset shows the total number of people by race that have tested positive for COVID. The number that have tested negative by race is not reported often enough on negative tests to include in this dataset. "
format = "API"
name = "2020 - 2024 COVID Cases by Race (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#covid_cases_by_race"

[[resources]]
description = ""
format = "HTML"
name = "2020 - 2024 COVID Cases by Race (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ea725f6890f920015c17af8/representationdetails/5f0db610b084460016abaf14/"
+++


