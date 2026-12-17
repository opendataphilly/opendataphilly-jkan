+++
area_of_interest = "City of Philadelphia"
category = ["Elections / Politics"]
license = "City of Philadelphia License"
maintainer = "Seth Bluestein"
maintainer_email = "seth.bluestein@phila.gov"
maintainer_phone = "215-557-3600"
metadata_modified = "2026-12-13"
notes = "The locations of polling places in Philadelphia, along with parking code and building accessibility code attribute markers. Data is originally provided by the Philadelphia City Commissioners and is continuously updated in correspondence with the City Commissioners website, www.philadelphiavotes.com."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "polling-places"
source = ""
tags = ["City Commissioners", "polling places"]
title = "Polling Places"
usage = "Public Use"

[[resources]]
description = "Use the Atlas app to find a polling place near you. This app was created by the City of Philadelphia municipal government."
format = "HTML"
name = "Polling Places Locator - Atlas (App)"
url = "https://atlas.phila.gov/"

[[resources]]
description = "Use this app to find an election office and mail-in ballot drop-off locations near you. This app was created by the City of Philadelphia municipal government."
format = "HTML"
name = "Election Office and Mail-in Ballot Drop-off Locations (App)"
url = "https://vote.phila.gov/ballot-drop-off/"

[[resources]]
description = ""
format = "CSV"
name = "Polling Places (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+polling_places&filename=polling_places&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Polling Places (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+polling_places&filename=polling_places&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Polling Places (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+polling_places&filename=polling_places&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Polling Places (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#polling_places"

[[resources]]
description = ""
format = "HTML"
name = "Polling Places (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543867e20583086178c4f68/representationdetails/5571b1bce4fb1d91393c2157/"
+++


