+++
area_of_interest = "City of Philadelphia"
category = ["Budget / Finance", "Economy"]
license = "City of Philadelphia License"
maintainer = ""
maintainer_email = "lbecertification@phila.gov"
metadata_modified = "2026-12-13"
notes = """
The City of Philadelphia gives preference to certified local businesses through its Local Business Entity program. This dataset provides a list of currently certified local businesses registered with the City of Philadelphia.\r
\r
For more information, visit:\r
https://www.phila.gov/departments/procurement-department/local-preference/"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "city-registered-local-businesses"
source = ""
tags = ["Department of Procurement", "business", "businesses", "contracting", "contracts"]
title = "City-Registered Local Businesses"

[[resources]]
description = ""
format = "APPLICATION"
name = "Search local business entities app (HTML)"
url = "https://www.phila.gov/departments/procurement-department/local-preference/local-business-entity-listing/"

[[resources]]
description = ""
format = "CSV"
name = "City-Registered Local Businesses (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=registered_local_businesses&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT * FROM registered_local_businesses ORDER BY business_name ASC"

[[resources]]
description = ""
format = "API"
name = "City-Registered Local Businesses (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#registered_local_businesses"

[[resources]]
description = ""
format = "HTML"
name = "City-Registered Local Businesses (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/609bdbbeb73ca4001bcbf275/representationdetails/609bdbbfb73ca4001bcbf279/"
+++


