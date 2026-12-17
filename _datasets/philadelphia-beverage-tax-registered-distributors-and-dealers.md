+++
area_of_interest = "City of Philadelphia"
category = ["Budget / Finance", "Economy", "Food", "Health / Human Services"]
created = "2019-10-08"
license = "City of Philadelphia License"
maintainer = "Rebecca Lopez-Kriss"
maintainer_email = "rebecca.lopezkriss@phila.gov"
metadata_modified = "2026-12-15"
notes = """
**This data has stopped receiving updates. We're working to reestablish automation by the end of 2022.**\r
\r
This dataset provides a list of businesses that have registered as sweetened beverage distributors or dealers that file and pay the tax. The search application built off of this dataset allows businesses to find or confirm that their distributors or dealers are registered. Please note that this dataset shows only those Registered Distributors and Registered Dealers who consented to share their information publicly and thus this list may not be a comprehensive list of all who have registered. \r
\r
[Find out more about the Philadelphia Beverage Tax here](https://www.phila.gov/services/payments-assistance-taxes/business-taxes/philadelphia-beverage-tax/)."""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "philadelphia-beverage-tax-registered-distributors-and-dealers"
source = ""
tags = ["Revenue Department"]
title = "Philadelphia Beverage Tax Registered Distributors and Dealers"

[[resources]]
description = ""
format = "HTML"
name = "Registered Distributors (Application)"
url = "https://www.phila.gov/pbt-registered-distributors/"

[[resources]]
description = ""
format = "CSV"
name = "Registered Distributors (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+beverage_tax_registration_data&filename=beverage_tax_registration_data&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = ""
format = "SHP"
name = "Registered Distributors (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+beverage_tax_registration_data&filename=beverage_tax_registration_data5&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "Registered Distributors (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+beverage_tax_registration_data&filename=beverage_tax_registration_data&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "Registered Distributors (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#beverage_tax_registration_data"

[[resources]]
description = ""
format = "HTML"
name = "Registered Distributors (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5d1bb61aa234db0010b16483/representationdetails/5d1bb61ba234db0010b16487/"
+++


