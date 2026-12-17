+++
area_of_interest = "City of Philadelphia"
category = ["Environment", "Health / Human Services"]
created = "2019-05-22"
license = "City of Philadelphia License"
maintainer = "Portia Egan"
maintainer_email = "portia.egan@phila.gov"
metadata_modified = "2026-12-13"
notes = "DHCD supports the Energy Coordinating Agency’s (ECA) Neighborhood Energy Centers, through which residents can complete applications to seek bill payment assistance, learn how to conserve water, gas and electricity, and obtain energy counseling."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "neighborhood-energy-centers"
source = ""
tags = ["neighborhoods", "energy", "utilities", "water", "gas", "electricity"]
title = "Neighborhood Energy Centers"

[[resources]]
description = ""
format = "CSV"
name = "Neighborhood Energy Centers (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Neighborhood Energy Centers (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Neighborhood Energy Centers (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+neighborhood_energy_centers&filename=neighborhood_energy_centers&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Neighborhood Energy Centers (API)"
url = "https://phl.carto.com/api/v2/sql?q=select+*+from+neighborhood_energy_centers"

[[resources]]
description = ""
format = "HTML"
name = "Neighborhood Energy Centers (Metadata)"
url = "https://metadata.phila.gov/index.html#home/datasetdetails/5cdace7d97ffd6000baedab5/representationdetails/5cdace7f97ffd6000baedab9/"
+++


