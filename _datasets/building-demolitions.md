+++
area_of_interest = "City of Philadelphia"
category = ["Economy", "Planning / Zoning", "Public Safety", "Real Estate / Land Records"]
created = "2017-11-02"
license = "City of Philadelphia License"
maintainer = "ligisteam@phila.gov"
maintainer_email = "LIGISTEAM@phila.gov"
metadata_modified = "2026-12-13"
notes = """
Inventory of building demolitions occurring within the City of Philadelphia. This includes both demolitions performed by private owners/contractors and by the Department of Licenses and Inspections due to dangerous building conditions. \r
\r
Updated daily."""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "building-demolitions"
source = ""
tags = ["Department of Licenses and Inspections"]
title = "Building Demolitions"

[[resources]]
description = ""
format = "HTML"
name = "Demolitions (Visualization)"
url = "https://data.phila.gov/visualizations/li-demolitions/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Demolitions (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+demolitions&filename=demolitions&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Demolitions (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+demolitions&filename=demolitions&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Demolitions (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+demolitions&filename=demolitions&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Demolitions (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#demolitions"

[[resources]]
description = ""
format = "HTML"
name = "L&I Demolitions (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/58dbd271fe779d33cf0e8cad/representationdetails/5e989bd68d478300195737b0/"
+++


