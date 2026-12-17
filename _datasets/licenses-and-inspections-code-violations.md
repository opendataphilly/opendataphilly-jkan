+++
area_of_interest = "City of Philadelphia"
category = ["Public Safety", "Real Estate / Land Records"]
license = "City of Philadelphia License"
maintainer = "LIGISTEAM@phila.gov"
maintainer_email = "LIGISTEAM@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = """
Violations issued by the Department of Licenses and Inspections in reference to the Philadelphia Building Construction and Occupancy Code.\r
\r
**Please note that L&I Violations is a very large dataset. To see all violations, download all datasets for all years.** \r
\r
**If you are comfortable with APIs, you can also use the API links to access this data. You can learn more about how to use the API at Carto’s SQL API site and in the Carto guide in the section on making calls to the API.**\r
"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "licenses-and-inspections-code-violations"
source = ""
tags = ["Department of Licenses and Inspections", "code violations", "contractors", "dangerous buildings"]
title = "Licenses and Inspections Code Violations"

[[resources]]
description = ""
format = "HTML"
name = "L&I Violations (Visualization)"
url = "https://data.phila.gov/visualizations/li-violations/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2025 to 2027 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2025-01-01' AND violationdate < '2028-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2022 to 2024 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2022-01-01' AND violationdate < '2025-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2019 to 2021 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2019-01-01' AND violationdate < '2022-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2016 to 2018 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2016-01-01' AND violationdate < '2019-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2013 to 2015 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2013-01-01' AND violationdate < '2016-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2010 to 2012 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2010-01-01' AND violationdate < '2013-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violations - 2007 to 2009 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=violations&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT *, ST_Y(the_geom) AS lat, ST_X(the_geom) AS lng FROM violations WHERE violationdate >= '2007-01-01' AND violationdate < '2010-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2025 to 2027 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2025-01-01' AND violationdate < '2028-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2022 to 2024 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2022-01-01' AND violationdate < '2025-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2019 to 2021 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2019-01-01' AND violationdate < '2022-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2016 to 2018 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2016-01-01' AND violationdate < '2019-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2013 to 2015 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2013-01-01' AND violationdate < '2016-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2010 to 2012 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2010-01-01' AND violationdate < '2013-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Violations - 2007 to 2009 (SHP)"
url = "https://phl.carto.com/api/v2/sql?filename=violations&format=shp&skipfields=cartodb_id&q=SELECT * FROM violations WHERE violationdate >= '2007-01-01' AND violationdate < '2010-01-01'"

[[resources]]
description = ""
format = "API"
name = "L&I Violations (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#violations"

[[resources]]
description = ""
format = "HTML"
name = "L&I Violations (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e99bab227c80700158695b0/"

[[resources]]
description = ""
format = "HTML"
name = "L&I Unsafe Buildings (Visualization)"
url = "https://data.phila.gov/visualizations/li-unsafe/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Unsafe Buildings (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+unsafe&filename=unsafe&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Unsafe Buildings (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Unsafe Buildings (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+unsafe&filename=unsafe&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Unsafe Buildings (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#unsafe"

[[resources]]
description = ""
format = "HTML"
name = "L&I Unsafe Buildings (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98b247c4d4770015ca69f7/"

[[resources]]
description = ""
format = "HTML"
name = "L&I Imminently Dangerous (Visualization)"
url = "https://data.phila.gov/visualizations/li-imminently-dangerous/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Imminently Dangerous Buildings (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+imm_dang&filename=imm_dang&format=csv&skipfields=cartodb_id"

[[resources]]
description = ""
format = "SHP"
name = "L&I Imminently Dangerous Buildings (SHP)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=shp&skipfields=cartodb_id"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Imminently Dangerous Buildings (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+imm_dang&filename=imm_dang&format=geojson&skipfields=cartodb_id"

[[resources]]
description = ""
format = "API"
name = "L&I Imminently Dangerous Buildings (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#imm_dang"

[[resources]]
description = ""
format = "HTML"
name = "L&I Imminently Dangerous Buildings (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/5e98add33441510015135305/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Violation Definition (CSV)"
url = "https://hub.arcgis.com/api/v3/datasets/d9753daaefcb47cebabbfb9f9f344a91_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1"

[[resources]]
description = ""
format = "API"
name = "L&I Violation Definition (API)"
url = "https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/VIOLATION_DEFINITION/FeatureServer/0/query?where=1%3D1"

[[resources]]
description = ""
format = "HTML"
name = "L&I Violation Definition (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60f6cc83d3d51d00211c2c5e/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Contractor Violations (CSV)"
url = "https://hub.arcgis.com/api/v3/datasets/dbc8c4b06d3c40aab87d48a5fcdafc58_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1"

[[resources]]
description = ""
format = "API"
name = "L&I Contractor Violations (API)"
url = "https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/CONTRACTOR_VIOLATIONS/FeatureServer/0/query?outFields=*&where=1%3D1"

[[resources]]
description = ""
format = "HTML"
name = "L&I Contractor Violations (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543ca7a5c4ae4cd66d3ff86/representationdetails/60a56925ef206f001ed69179/"
+++


