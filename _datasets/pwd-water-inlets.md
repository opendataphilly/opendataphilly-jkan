+++
area_of_interest = "City of Philadelphia"
category = ["Environment"]
created = "2014-12-08"
license = "City of Philadelphia License"
maintainer = "Larry Szarek"
maintainer_email = "Larry.Szarek@phila.gov"
metadata_modified = "2026-12-13"
notes = """
This point layer contains all the wastewater and stormwater inlets in Philadelphia with latitude and longitude coordinates. \r
\r
"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "pwd-water-inlets"
source = ""
tags = ["Philadelphia Water Department", "visualization"]
title = "Water Inlets"
usage = "Public Use"

[[resources]]
description = ""
format = "HTML"
name = "Water Inlets (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543864920583086178c4e87/representationdetails/55438a889b989a05172d0d07/"

[[resources]]
description = ""
format = "CSV"
name = "Water Inlets (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Water Inlets (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Water Inlets (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+inlets&filename=inlets&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Water Inlets (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#inlets"
+++


