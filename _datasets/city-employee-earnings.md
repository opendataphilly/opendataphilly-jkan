+++
area_of_interest = "City of Philadelphia"
category = ["Budget / Finance", "Economy"]
license = "City of Philadelphia License"
maintainer_email = "catherine.lamb@phila.gov"
metadata_modified = "2026-12-13"
modified = "R/P3M"
notes = """
__This data does not necessarily represent current salaries of employees and is intended for informational purposes only. Formal requests to document salary details or other personnel information should be made through the [City's Human Resources department](https://www.phila.gov/departments/office-of-human-resources/).__\r
\r
Earnings for all City employees, including elected officials and Court staff.  Data since 2019 up to the most recent quarter of this year. Please note that since  employee counts fluctuate throughout the year, the sum  of the BASE_SALARY field does not reflect the total budgeted amount. Also, when the BASE_SALARY column is blank, it represents part-time, temporary, or seasonal employees paid by the hour. Please see [metadata](https://metadata.phila.gov/#home/datasetdetails/5543865520583086178c4ebd/representationdetails/604284dc49a209001d746460/?view_287_per_page=25&view_287_page=1) for detailed explanations of each field."""
organization = "City of Philadelphia"
schema = "philadelphia"
slug = "city-employee-earnings"
source = ""
tags = ["earnings", "employee salaries", "overtime", "salaries", "wages"]
title = "City Employee Earnings"

[[resources]]
description = "A visualization of the latest  available quarter's data on City of Philadelphia employee earnings."
format = "HTML"
name = "Employee Earnings (Visualization)"
url = "https://data.phila.gov/visualizations/employee-earnings/"

[[resources]]
description = "Data from Calendar Year (CY) 2019 Q2 to the latest quarter"
format = "CSV"
name = "Employee Earnings - 2019 to this year's most recent quarter (CSV)"
url = "https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+employee_earnings&filename=employee_earnings&format=csv&skipfields=cartodb_id"

[[resources]]
description = "Data from Calendar Year (CY) 2019 Q2 to the latest quarter"
format = "API"
name = "Employee Earnings - 2019 to this year's most recent quarter(API)"
url = "https://cityofphiladelphia.github.io/carto-api-explorer/#employee_earnings"

[[resources]]
description = ""
format = "HTML"
name = "Employee Earnings - 2019 to this year's most recent quarter (Metadata)"
url = "https://metadata.phila.gov/#home/datasetdetails/5543865520583086178c4ebd/representationdetails/604284dc49a209001d746460/?view_287_per_page=25&view_287_page=1"
+++


