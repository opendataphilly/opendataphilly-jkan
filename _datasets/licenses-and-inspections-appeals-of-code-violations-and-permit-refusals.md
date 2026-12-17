+++
area_of_interest = "City of Philadelphia"
category = ["Planning / Zoning", "Public Safety", "Real Estate / Land Records"]
created = "2016-09-22"
license = "City of Philadelphia License"
maintainer = "ligisteam@phila.gov"
maintainer_email = "LIGISTEAM@phila.gov"
metadata_modified = "2026-12-15"
notes = """
The Department of Licenses and Inspections accepts applications for appeals of various violations, refusals, revocations, and denials to the following Boards:\r
*Board of Building Standards \r
*Licenses and Inspections (L&I) Review Board\r
*Zoning Board of Adjustments \r
\r
For more information, please visit https://www.phila.gov/departments/department-of-licenses-and-inspections/appeals/ \r
\r
The Court Appeals datasets provides details about Appeals that went to court and what the status/results of the court proceedings are. Some Appeal numbers could have multiple appeal types, so those are provided as a dataset below as well. \r
\r
The Board Decisions datasets shows the decisions made by the Appeal Boards (LIRB, ZBA, BBS).\r
\r
"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "licenses-and-inspections-appeals-of-code-violations-and-permit-refusals"
source = ""
tags = ["Department of Licenses and Inspections", "appeals"]
title = "Licenses and Inspections Appeals of Code Violations and Permit Refusals"

[[resources]]
description = ""
format = "CSV"
name = "L&I Appeals (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+appeals&filename=appeals&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Appeals (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+appeals&filename=appeals&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Appeals (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+appeals&filename=appeals&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Appeals (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#appeals"

[[resources]]
description = ""
format = "HTML"
name = "L&I Appeals (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543864d20583086178c4e9c/representationdetails/5e9751361ed3930016d62645/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Court Appeals (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+court_appeals&filename=court_appeals&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Court Appeals (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+court_appeals&filename=court_appeals&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Court Appeals (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+court_appeals&filename=court_appeals&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Court Appeals (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#court_appeals"

[[resources]]
description = ""
format = "HTML"
name = "L&I Court Appeals (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5982021bae62375051e8e369/representationdetails/5e98979c1c7151001706ef09/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Board Decisions (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+board_decisions&filename=board_decisions&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Board Decisions (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+board_decisions&filename=board_decisions&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Board Decisions (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+board_decisions&filename=board_decisions&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Board Decisions (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#board_decisions"

[[resources]]
description = ""
format = "HTML"
name = "L&I Board Decisions (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5981e6ae90e53c5054148db1/representationdetails/5e9864449452850017b87407/"
+++


