+++
area_of_interest = "City of Philadelphia"
category = ["Budget / Finance", "Economy"]
license = "City of Philadelphia License"
maintainer = "Jerome Lomax"
maintainer_email = "jerome.lomax@phila.gov"
metadata_modified = "2026-12-13"
notes = """
The table below shows which job positions have received a waiver from the following residency requirements.\r
\r
To get a job with the City, you must fulfill certain residency requirements:\r
-Exempt positions: You must move to Philadelphia within six months after your appointment date.\r
-Civil service positions: you must live in Philadelphia for one year before your appointment date."""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "residency-waivers"
source = ""
tags = ["civil service"]
title = "Residency Waivers"

[[resources]]
description = ""
format = "CSV"
name = "Residency Waivers (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=residency_waiver&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20hr_residency_waiver"

[[resources]]
description = ""
format = "API"
name = "Residency Waivers (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#hr_residency_waiver&_ga=2.65066478.1515099794.1661192637-1072789116.1634663221"

[[resources]]
description = ""
format = "HTML"
name = "Residency Waivers (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/63065d27c87ca20022c50942/representationdetails/63065d27c87ca20022c50951/"
+++


