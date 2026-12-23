---
area_of_interest: City of Philadelphia
category:
- Economy
created: null
license: City of Philadelphia License
maintainer: ''
maintainer_email: ''
maintainer_link: null
maintainer_phone: null
notes: "A database of all Minority/Women/Disable Owned (MWD) owned businesses that\
  \ are registered with the City of Philadelphia's Office of Economic Opportunity\
  \ (OEO)."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: HTML
  name: OEO Search App (Application)
  url: https://phila.sbecompliance.com/
- description: ''
  format: CSV
  name: Registered MWD Owned Businesses (CSV)
  url: https://phl.carto.com/api/v2/sql?q=SELECT+*+FROM+oeo_registry&filename=oeo_registry&format=csv&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: HTML
  name: Registered MWD Owned Businesses (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#oeo_registry
- description: ''
  format: HTML
  name: Registered MWD Owned Businesses (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543867b20583086178c4f59/representationdetails/5579e08f597e56d77b402f91/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  name: OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/economy/oeo_registry/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/economy/oeo_registry/oeo_registry.parquet
schema: philadelphia
source: ''
tags:
- Commerce Department
- Equity
time_period: null
title: OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises
usage: null
---
