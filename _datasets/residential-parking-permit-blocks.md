+++
area_of_interest = "City of Philadelphia"
category = ["Transportation"]
created = "2015-06-02"
license = "City of Philadelphia License"
maintainer = ""
maintainer_email = ""
metadata_modified = "2026-12-13"
notes = "Trouble downloading or have questions about this City dataset? Visit the [OpenDataPhilly Discussion Group](http://www.phila.gov/data/discuss/)"
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "residential-parking-permit-blocks"
source = ""
tags = ["Philadelphia Parking Authority"]
title = "Residential Parking Permit Blocks"

[[resources]]
description = ""
format = "CSV"
name = "Residential Parking Permit Blocks (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+residential_parking_permit_blocks&filename=residential_parking_permit_blocks&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Residential Parking Permit Blocks (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+residential_parking_permit_blocks&filename=residential_parking_permit_blocks&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "Residential Parking Permit Blocks (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+residential_parking_permit_blocks&filename=residential_parking_permit_blocks&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "HTML"
name = "Residential Parking Permit Blocks (API Documentation)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#residential_parking_permit_blocks"

[[resources]]
description = ""
format = "HTML"
name = "Residential Parking Permit Blocks Metadata"
url = "https://metadata.phila.gov/#home/datasetdetails/556dfd836c7888b92ed5a367/representationdetails/556dfe215b3f4fa164630a33/"
+++


