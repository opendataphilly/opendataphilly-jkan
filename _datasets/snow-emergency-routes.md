---
area_of_interest: City of Philadelphia
category:
- Transportation
created: null
license: City of Philadelphia License
maintainer: ''
maintainer_email: 'max.steinbrenner@phila.gov'
maintainer_link: null
maintainer_phone: null
notes: "From the Streets Department snow emergency route page\r\n\r\nWhen snow accumulations\
  \ approach emergency status, the Managing Director may declare a snow emergency.\
  \ Once emergency status is declared, the City's 110 miles of Snow Emergency Routes\
  \ receive priority. Owners of vehicles and dumpsters must move them to alternate\
  \ parking spaces so City forces can clear snow from curb-to-curb on the emergency\
  \ routes. Any vehicle remaining on a Snow Emergency Route during the declared Snow\
  \ Emergency will be ticketed and towed. If your car is towed, call 215-686-SNOW\
  \ for its location. Do NOT call 911.\r\nThe snow-emergency-routes.csv file was created\
  \ from the table on the Streets Department snow emergency route page. I used this\
  \ file to generate the snow-emergency-route-segment-ids.csv file.\r\n\r\nThe snow-emergency-route-segment-ids.csv\
  \ file contains the IDs of all of the street segments that are classified as snow\
  \ emergency routes. The snow emergency routes shapefile/geojson is built by filtering\
  \ the street centerline layer to include only those rows where the seg_id is contained\
  \ in this list."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: ''
  format: CSV
  name: Snow Emergency Routes (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/cf149f735ffd4b298b824bf42a1f7cb3_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: ''
  format: SHP
  name: Snow Emergency Routes (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/cf149f735ffd4b298b824bf42a1f7cb3_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: ''
  format: GeoJSON
  name: Snow Emergency Routes (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/cf149f735ffd4b298b824bf42a1f7cb3_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: ''
  format: HTML
  name: Snow Emergency Routes (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/SNOW_EMERGENCY_ROUTES/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: Snow Emergency Routes (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/555f8132f15fcb6c6ed4412d/representationdetails/55438ab49b989a05172d0d54/?view_286_sort=field_12|asc
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Snow Emergency Routes (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/transportation/snow_emergency_routes/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/transportation/snow_emergency_routes/snow_emergency_routes.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Snow Emergency Routes (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/transportation/snow_emergency_routes/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/transportation/snow_emergency_routes/snow_emergency_routes.pmtiles
schema: philadelphia
source: ''
tags:
- Streets Department
- snow
- emergency
time_period: null
title: Snow Emergency Routes
usage: null
---
