---
area_of_interest: City of Philadelphia
category:
- Public Safety
created: null
license: City of Philadelphia License
maintainer: publicsafetygis@phila.gov
maintainer_email: publicsafetygis@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Point data of all First Judicial District of PA courts. Aside from the courts\
  \ and locations, a main telephone number was added for each court. All information\
  \ was provided by https://www.courts.phila.gov/locations/\r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: 'Update Frequency: As Needed'
  format: CSV
  name: Court Locations (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/66f1ce835bb94d51913c5ccd69d0e868_0/downloads/data?format=csv&spatialRefId=2272&where=1%3D1
- description: 'Update Frequency: As Needed'
  format: SHP
  name: Court Locations (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/66f1ce835bb94d51913c5ccd69d0e868_0/downloads/data?format=shp&spatialRefId=2272&where=1%3D1
- description: 'Update Frequency: As Needed'
  format: GeoJSON
  name: Court Locations (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/66f1ce835bb94d51913c5ccd69d0e868_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: 'Update Frequency: As Needed'
  format: API
  name: Court Locations (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/Courts/FeatureServer/0/query?outFields=*&where=1%3D1
- description: 'Update Frequency: As Needed'
  format: HTML
  name: Court Locations (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/557f30c6dcec614c29ce8b70/representationdetails/557f30e4c579ea311699bb4d/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Courts (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/courts/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/courts/courts.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Courts (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/courts/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/courts/courts.pmtiles
schema: philadelphia
source: https://www.courts.phila.gov/locations/
tags:
- Philadelphia Police Department
time_period: null
title: Courts
usage: null
---
