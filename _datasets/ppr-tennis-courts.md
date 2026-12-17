+++
area_of_interest = "City of Philadelphia"
category = ["Health / Human Services", "Parks / Recreation"]
created = "2019-06-18"
license = "City of Philadelphia License"
maintainer = "Chris Park"
maintainer_email = "chris.park@phila.gov"
metadata_modified = "2026-12-13"
notes = "Displays the locations of tennis courts located within properties maintained by Philadelphia Parks and Recreation (PPR)."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "ppr-tennis-courts"
source = ""
tags = ["Philadelphia Parks and Recreation"]
title = "PPR Tennis Courts"

[[resources]]
description = ""
format = "CSV"
name = "Tennis Courts (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Tennis Courts (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Tennis Courts (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_tennis_courts&filename=ppr_tennis_courts&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Tennis Courts (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppr_tennis_courts"

[[resources]]
description = ""
format = "HTML"
name = "Tennis Courts (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ce2faa71f71bc045f20aac7/representationdetails/5ce2faa91f71bc045f20aade/"
+++


