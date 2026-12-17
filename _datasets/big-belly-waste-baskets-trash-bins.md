+++
area_of_interest = "City of Philadelphia"
category = ["Environment"]
license = "City of Philadelphia License"
maintainer = "Max Steinbrenner"
maintainer_email = "max.steinbrenner@phila.gov"
metadata_modified = "2026-12-13"
notes = "Big Belly brand waste baskets maintained/collected by the City of Philadelphia."
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "big-belly-waste-baskets-trash-bins"
source = ""
tags = ["Streets Department", "trash"]
title = "Big Belly Waste Baskets (Trash Bins)"

[[resources]]
description = ""
format = "CSV"
name = "Big Belly Waste Baskets (Trash Bins) (CSV)"
url = "https://data.phila.gov/carto/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+wastebaskets_big_belly&filename=wastebaskets_big_belly&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Big Belly Waste Baskets (Trash Bins) (GeoJSON)"
url = "https://data.phila.gov/carto/api/v2/sql?q=SELECT+*+FROM+wastebaskets_big_belly&filename=wastebaskets_big_belly&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "Big Belly Waste Baskets (Trash Bins) (SHP)"
url = "https://data.phila.gov/carto/api/v2/sql?q=SELECT+*+FROM+wastebaskets_big_belly&filename=wastebaskets_big_belly&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "HTML"
name = "Big Belly Waste Baskets (Trash Bins) (API Documentation)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#wastebaskets_big_belly"

[[resources]]
description = ""
format = "CSV"
name = "Big Belly Waste/Trash Bins (CSV)"
url = "https://hub.arcgis.com/api/v3/datasets/f8309c5b19e147cea5cb4d83f3d0d85f_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1"

[[resources]]
description = ""
format = "SHP"
name = "Big Belly Waste/Trash Bins (SHP)"
url = "https://hub.arcgis.com/api/v3/datasets/f8309c5b19e147cea5cb4d83f3d0d85f_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1"

[[resources]]
description = ""
format = "GeoJSON"
name = "Big Belly Waste/Trash Bins (GeoJSON)"
url = "https://hub.arcgis.com/api/v3/datasets/f8309c5b19e147cea5cb4d83f3d0d85f_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1"

[[resources]]
description = ""
format = "API"
name = "Big Belly Waste/Trash Bins (API)"
url = "https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/WasteBaskets_Big_Belly/FeatureServer/0/query?outFields=*&where=1%3D1"

[[resources]]
description = ""
format = "HTML"
name = "Big Belly Waste/Trash Bins (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/555f8139f15fcb6c6ed4414f/representationdetails/556de53bcf0e0dca19464e91/"
+++


