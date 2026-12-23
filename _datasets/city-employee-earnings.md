---
area_of_interest: City of Philadelphia
category:
- Budget / Finance
- Economy
created: null
license: City of Philadelphia License
maintainer: null
maintainer_email: catherine.lamb@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "__This data does not necessarily represent current salaries of employees and\
  \ is intended for informational purposes only. Formal requests to document salary\
  \ details or other personnel information should be made through the [City's Human\
  \ Resources department](https://www.phila.gov/departments/office-of-human-resources/).__\r\
  \n\r\nEarnings for all City employees, including elected officials and Court staff. \
  \ Data since 2019 up to the most recent quarter of this year. Please note that since \
  \ employee counts fluctuate throughout the year, the sum \
  \ of the BASE_SALARY field does not reflect the total budgeted amount. Also, when\
  \ the BASE_SALARY column is blank, it represents part-time, temporary, or seasonal\
  \ employees paid by the hour. Please see [metadata](https://metadata.phila.gov/#home/datasetdetails/5543865520583086178c4ebd/representationdetails/604284dc49a209001d746460/?view_287_per_page=25&view_287_page=1)\
  \ for detailed explanations of each field."
metadata_modified: 2026-12-22
modified: R/P3M
organization: City of Philadelphia
resources:
- description: "A visualization of the latest  available quarter's data on City of Philadelphia employee earnings."
  format: HTML
  name: Employee Earnings (Visualization)
  url: https://data.phila.gov/visualizations/employee-earnings/
- description: 'Data from Calendar Year (CY) 2019 Q2 to the latest quarter'
  format: CSV
  name: "Employee Earnings - 2019 to this year's most recent quarter (CSV)"
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+employee_earnings&filename=employee_earnings&format=csv&skipfields=cartodb_id
- description: "Data from Calendar Year (CY) 2019 Q2 to the latest quarter"
  format: API
  name: Employee Earnings - 2019 to this year's most recent quarter(API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#employee_earnings
- description: ''
  format: HTML
  name: Employee Earnings - 2019 to this year's most recent quarter (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543865520583086178c4ebd/representationdetails/604284dc49a209001d746460/?view_287_per_page=25&view_287_page=1
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: City Employee Earnings (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/city_employee_earnings/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/city_employee_earnings/city_employee_earnings.parquet
schema: philadelphia
source: ''
tags:
- earnings
- employee salaries
- overtime
- salaries
- wages
time_period: null
title: City Employee Earnings
usage: null
---
