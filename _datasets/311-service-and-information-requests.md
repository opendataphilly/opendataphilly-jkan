+++
area_of_interest = "City of Philadelphia"
category = ["Environment", "Health / Human Services", "Transportation"]
license = "City of Philadelphia License"
maintainer = ""
maintainer_email = "311datarequest@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = """
This represents all service and information requests since December 8th, 2014 submitted to Philly311 via the 311 mobile application, calls, walk-ins, emails, the 311 website or social media. \r
\r
**Please note that this is a very large dataset. Unless you are comfortable working with APIs, we recommend using the [visualization](https://data.phila.gov/visualizations/311-requests/) to explore the data.**\r
\r
If you are comfortable with APIs, you can also use the API links to access this data. You can learn more about how to use the API at [Carto’s SQL API site](https://carto.com/developers/sql-api/)  and in the [CARTO guide in the section on making calls to the API](https://carto.com/developers/sql-api/guides/making-calls/).**"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "311-service-and-information-requests"
source = ""
tags = ["maintenance", "repairs", "information requests"]
title = "311 Service and Information Requests"

[[resources]]
description = ""
format = "HTML"
name = "311 Requests - Full Dataset (Visualization)"
url = "https://data.phila.gov/visualizations/311-requests/"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2026 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272026-01-01%27%20AND%20requested_datetime%20%3C%20%272027-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2025 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272025-01-01%27%20AND%20requested_datetime%20%3C%20%272026-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2024 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272024-01-01%27%20AND%20requested_datetime%20%3C%20%272025-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2023 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272023-01-01%27%20AND%20requested_datetime%20%3C%20%272024-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2022 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272022-01-01%27%20AND%20requested_datetime%20%3C%20%272023-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2021 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20public_cases_fc%20WHERE%20requested_datetime%20%3E=%20%272021-01-01%27%20AND%20requested_datetime%20%3C%20%272022-01-01%27"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2020 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2020-01-01' AND requested_datetime < '2021-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2019 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2019-01-01' AND requested_datetime < '2020-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2018 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2018-01-01' AND requested_datetime < '2019-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2017 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2017-01-01' AND requested_datetime < '2018-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2016 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2016-01-01' AND requested_datetime < '2017-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2015 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2015-01-01' AND requested_datetime < '2016-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "311 Requests for 2014 (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2014-01-01' AND requested_datetime < '2015-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2026 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2026-01-01' AND requested_datetime < '2027-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2025 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2025-01-01' AND requested_datetime < '2026-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2024 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2024-01-01' AND requested_datetime < '2025-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2023 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2023-01-01' AND requested_datetime < '2024-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2022 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2022-01-01' AND requested_datetime < '2023-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2021 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2021-01-01' AND requested_datetime < '2022-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2020 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2020-01-01' AND requested_datetime < '2021-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2019 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2019-01-01' AND requested_datetime < '2020-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2018 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2018-01-01' AND requested_datetime < '2019-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2017 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2017-01-01' AND requested_datetime < '2018-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2016 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2016-01-01' AND requested_datetime < '2017-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2015 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2015-01-01' AND requested_datetime < '2016-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "311 Requests for 2014 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=public_cases_fc&format=shp&skipfields=cartodb_id&q=SELECT * FROM public_cases_fc WHERE requested_datetime >= '2014-01-01' AND requested_datetime < '2015-01-01'"

[[resources]]
description = ""
format = "HTML"
name = "311 Requests - Full Dataset (API Documentation)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#public_cases_fc"

[[resources]]
description = ""
format = "HTML"
name = "311 Requests (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543864d20583086178c4e98/representationdetails/5762e19fa237544b2ecfe722/"
+++


