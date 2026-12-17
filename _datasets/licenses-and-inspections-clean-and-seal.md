+++
area_of_interest = "City of Philadelphia"
category = ["Planning / Zoning", "Real Estate / Land Records"]
created = "2016-09-22"
license = "City of Philadelphia License"
maintainer = "ligisteam@phila.gov"
maintainer_email = "LIGISTEAM@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = """
Address, date of abatement, and more for properties that have been cleaned and sealed by the L&I Clean & Seal Unit.\r
\r
\r
"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "licenses-and-inspections-clean-and-seal"
source = ""
tags = ["Department of Licenses and Inspections"]
title = "Licenses and Inspections Clean and Seal"

[[resources]]
description = ""
format = "HTML"
name = "L&I Clean and Seal (Visualization)"
url = "https://data.phila.gov/visualizations/li-clean-seal/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Clean and Seal (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+clean_seal&filename=clean_seal&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Clean and Seal (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+clean_seal&filename=clean_seal&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Clean and Seal (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+clean_seal&filename=clean_seal&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Clean and Seal (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#clean_seal"

[[resources]]
description = ""
format = "HTML"
name = "L&I Clean and Seal (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca725c4ae4cd66d3ff68/representationdetails/5e9875c5e5e4450016073dd3/"
+++


