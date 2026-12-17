+++
area_of_interest = "City of Philadelphia"
category = ["Environment", "Health / Human Services", "Parks / Recreation"]
created = "2019-06-18"
license = "City of Philadelphia License"
maintainer = "Chris Park"
maintainer_email = "chris.park@phila.gov"
metadata_modified = "2026-12-13"
notes = "Displays the locations of picnic sites located within Philadelphia Parks and Recreation boundaries. Picnic sites are denoted as any location with a picnic table."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "ppr-picnic-sites"
source = ""
tags = ["Philadelphia Parks and Recreation"]
title = "PPR Picnic Sites"

[[resources]]
description = ""
format = "CSV"
name = "Picnic Sites (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+ppr_picnic_sites&filename=ppr_picnic_sites&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Picnic Sites (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_picnic_sites&filename=ppr_picnic_sites&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Picnic Sites (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppr_picnic_sites&filename=ppr_picnic_sites&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Picnic Sites (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppr_picnic_sites"

[[resources]]
description = ""
format = "HTML"
name = "Picnic Sites (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5ce320f835d1480006084e0a/representationdetails/5ce320f835d1480006084e0e/"
+++


