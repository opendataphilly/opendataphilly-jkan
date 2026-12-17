+++
area_of_interest = "City of Philadelphia"
category = ["Public Safety"]
created = "2016-04-21"
license = "City of Philadelphia License"
maintainer = "publicsafetygis@phila.gov"
maintainer_email = "publicsafetygis@phila.gov"
metadata_modified = "2026-12-13"
notes = "City-wide shooting victims, including Police Officer-involved shootings"
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "shooting-victims"
source = ""
tags = ["Philadelphia Police Department"]
title = "Shooting Victims"

[[resources]]
description = "Guided tour of the data, contextualized with other datasets"
format = "HTML"
name = "Shooting Victims (Map Journal)"
url = "http://philadelphia.maps.arcgis.com/apps/MapJournal/index.html?appid=d498be2dde18426193679f5e9ce0e6e5"

[[resources]]
description = ""
format = "HTML"
name = "Shooting Victims (Visualization)"
url = "https://data.phila.gov/visualizations/shooting-victims/"

[[resources]]
description = ""
format = "CSV"
name = "Shooting Victims (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+shootings&filename=shootings&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Shooting Victims (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+shootings&filename=shootings&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "Shooting Victims (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+shootings&filename=shootings&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "HTML"
name = "Shooting Victims (API Documentation)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#shootings"

[[resources]]
description = ""
format = "HTML"
name = "Shooting Victims (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5719551277d6389f3005a610/representationdetails/5719551277d6389f3005a614/"
+++


