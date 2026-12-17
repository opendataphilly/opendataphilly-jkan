+++
area_of_interest = "City of Philadelphia"
category = ["Planning / Zoning", "Real Estate / Land Records"]
license = "City of Philadelphia License"
maintainer = "LIGISTEAM@phila.gov"
maintainer_email = "LIGISTEAM@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = """
The Department of Licenses & Inspections reviews construction plans and conducts building inspections to ensure the safety of the workers and the public. \r
\r
[Zoning permits](https://business.phila.gov/zoning-basics/) are issued to authorize new construction or additions to a building or to authorize the change of use in a building or ground.  \r
\r
[Building permits](https://www.phila.gov/services/permits-violations-licenses/build-rent-or-sell-a-property/get-a-building-permit/) are required before the start of a specific construction activity to enlarge, repair, change, add to or demolish a structure, and to install equipment or systems in a structure.  Depending on the scale or type of construction activity, it may need to be first authorized via a zoning permit. Permit contractors are also available as a dataset. Plumbing and electrical permits, among others, may also be required for new or existing buildings.\r
\r
**Please note that this is a very large dataset.** \r
\r
**If you are comfortable with APIs, you can also use the API links to access this data. You can learn more about how to use the API at Carto’s SQL API site and in the Carto guide in the section on making calls to the API.**"""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "licenses-and-inspections-building-and-zoning-permits"
source = ""
tags = ["Department of Licenses and Inspections"]
title = "Licenses and Inspections Building and Zoning Permits"

[[resources]]
description = ""
format = "HTML"
name = "L&I Building & Zoning Permits (Visualization)"
url = "https://data.phila.gov/visualizations/li-building-permits/"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2025 to 2027 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2022 to 2024 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2019 to 2021 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2016 to 2018 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2013 to 2015 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2010 to 2012 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'"

[[resources]]
description = ""
format = "CSV"
name = "L&I Building & Zoning Permits - 2007 to 2009 (CSV)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=csv&skipfields=cartodb_id&q=SELECT+*,+ST_Y(the_geom)+AS+lat,+ST_X(the_geom)+AS+lng+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2025 to 2027 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2022 to 2024 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2019 to 2021 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2016 to 2018 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2013 to 2015 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2010 to 2012 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'"

[[resources]]
description = ""
format = "SHP"
name = "L&I Building & Zoning Permits - 2007 to 2009 (SHP)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=shp&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2025 to 2027 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2025-01-01' AND permitissuedate < '2028-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2022 to 2024 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2022-01-01' AND permitissuedate < '2025-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2019 to 2021 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2019-01-01' AND permitissuedate < '2022-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2016 to 2018 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2016-01-01' AND permitissuedate < '2019-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2013 to 2015 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2013-01-01' AND permitissuedate < '2016-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2010 to 2012 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2010-01-01' AND permitissuedate < '2013-01-01'"

[[resources]]
description = ""
format = "GeoJSON"
name = "L&I Building & Zoning Permits - 2007 to 2009 (GeoJSON)"
url = "https://phl.carto.com/api/v2/sql?&filename=permits&format=geojson&skipfields=cartodb_id&q=SELECT+*+FROM+permits+WHERE+permitissuedate >= '2007-01-01' AND permitissuedate < '2010-01-01'"

[[resources]]
description = ""
format = "API"
name = "L&I Building & Zoning Permits - 2007 to present (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#permits"

[[resources]]
description = ""
format = "HTML"
name = "L&I Building and Zoning Permits (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543868920583086178c4f8f/representationdetails/5e9a01ac801624001585ca11/"

[[resources]]
description = ""
format = "CSV"
name = "Permit Contractors (CSV)"
url = "https://hub.arcgis.com/api/v3/datasets/f623fd49ff62452ba08f9dd34e402697_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1"

[[resources]]
description = ""
format = "API"
name = "Permit Contractors (API)"
url = "https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/PERMIT_CONTRACTORS/FeatureServer/0/query?outFields=*&where=1%3D1"

[[resources]]
description = ""
format = "HTML"
name = "Permit Contractors (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543868920583086178c4f8f/representationdetails/6375590d435286002131ea52/"
+++


