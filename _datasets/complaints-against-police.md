+++
area_of_interest = "City of Philadelphia"
category = ["Public Safety"]
license = "City of Philadelphia License"
maintainer = ""
maintainer_email = "michelle.argyriou@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P1M"
notes = """
As part of the Philadelphia Police Department's (PPD) accountability processes, PPD publishes four datasets: The Complaints Against Police (CAP) dataset documents the civilian complaints alleging police misconduct; the CAP Findings dataset provides demographic details of the police officer involved, the allegations, and the status of the PPD's Internal Affairs Division's investigation of and findings (if available) about the allegation; the Complainant Demographics dataset shows the race, sex, and age of each person who filed a complaint against a police officer by complaint number, and CAP History dataset details the timeline by which PPD released the complaint, concluded the investigation, and determined any resulting discipline. See metadata links below for dataset and field descriptions. Includes data from the past five years. Updated monthly.
Historical records for 2009-2012 are also available at: https://opendataphilly.org/datasets/complaints-against-police/ """
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "complaints-against-police"
source = ""
tags = ["Philadelphia Police Department", "complaints"]
title = "Complaints Against Police"

[[resources]]
description = "Updated monthly. "
format = "APPLICATION"
name = "Complaints Against Police (Web Application)"
url = "https://www.phillypolice.com/accountability/complaints/"

[[resources]]
description = "Updated monthly. "
format = "CSV"
name = "Complaints Against Police (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppd_complaints&filename=ppd_complaints&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = "Updated monthly. "
format = "API"
name = "Complaints Against Police (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppd_complaints"

[[resources]]
description = ""
format = "HTML"
name = "Complaints Against Police (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5a3827b4b9464c55711a0816/representationdetails/5a3827dbb954635579423e0f/"

[[resources]]
description = "Updated monthly. "
format = "CSV"
name = "CAP Findings (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppd_complaint_disciplines&filename=ppd_complaint_disciplines&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = "Updated monthly. "
format = "API"
name = "CAP Findings (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppd_complaint_disciplines"

[[resources]]
description = ""
format = "HTML"
name = "CAP Findings (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5a3827b4b9464c55711a0816/representationdetails/5a3827b6b9464c55711a081a/"

[[resources]]
description = "Updated monthly."
format = "CSV"
name = "Complainant Demographics (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+ppd_complainant_demographics&filename=ppd_complainant_demographics&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator"

[[resources]]
description = "Updated monthly."
format = "API"
name = "Complainant Demographics (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppd_complainant_demographics"

[[resources]]
description = ""
format = "HTML"
name = "Complainant Demographics (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5a3827b4b9464c55711a0816/representationdetails/5da768d5e1847000154b928a/"

[[resources]]
description = "Updated monthly."
format = "CSV"
name = "CAP History (CSV)"
url = "https://phl.carto.com/api/v2/sql?filename=ppd_complaints_history&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator&q=SELECT%20*%20FROM%20ppd_complaints_history"

[[resources]]
description = "Updated monthly."
format = "API"
name = "CAP History (API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#ppd_complaints_history"

[[resources]]
description = ""
format = "HTML"
name = "CAP History (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5a3827b4b9464c55711a0816/representationdetails/63c86b4ebe68e70012069642/"
+++


