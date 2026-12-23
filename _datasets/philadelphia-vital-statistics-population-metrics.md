---
area_of_interest: City of Philadelphia
category:
- Health / Human Services
created: null
license: City of Philadelphia License
maintainer: Philadelphia Department of Public Health
maintainer_email: epi@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Population metrics are provided at the census tract, planning district, and\
  \ citywide levels of geography. \r\n\r\nYou can find related vital statistics tables\
  \ that contain aggregate metrics on  [natality (births)](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-natality-births)\
  \ and [mortality (deaths)](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-mortality-deaths)\
  \ of Philadelphia residents as  well as [social determinants of health metrics](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh)\
  \ at the city and planning district levels of geography.  Please refer to the metadata\
  \ links below for variable definitions and [the technical notes document](https://metadata.phila.gov/index.html#home/datasetdetails/61c23fb963d616001ef54695/)\
  \ to access detailed technical notes and variable definitions.\r\n\r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: Interactive maps and charts of vital statistics and trends in natality (births), mortality (deaths), and population for Philadelphia residents.
  format: HTML
  name: PhilaStats Dashboard (Visualization)
  url: https://philadelphiapublichealth.shinyapps.io/philastats/
- description: '2010 to current available year '
  format: CSV
  name: 'Population Metrics by Census Tract (CSV) '
  url: https://hub.arcgis.com/api/v3/datasets/20332a074f0446b3b3190ba9d68b863e_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: '2010 to current available year '
  format: SHP
  name: 'Population Metrics by Census Tract (SHP) '
  url: https://hub.arcgis.com/api/v3/datasets/20332a074f0446b3b3190ba9d68b863e_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: '2010 to current available year '
  format: GeoJSON
  name: 'Population Metrics by Census Tract (GeoJSON) '
  url: https://hub.arcgis.com/api/v3/datasets/20332a074f0446b3b3190ba9d68b863e_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: '2010 to current available year '
  format: API
  name: 'Population Metrics by Census Tract (API) '
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/Vital_Population_CT/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: Population Metrics by Census Tract (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/61c23fb963d616001ef54695/representationdetails/61eb230b3675cd001e28a23c/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'Census tract'
  name: Population Metrics by Census Tract (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_ct/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_ct/vital_population_ct.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: 'Census tract'
  name: Population Metrics by Census Tract (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_ct/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_ct/vital_population_ct.pmtiles
- description: '2010 to current available year '
  format: CSV
  name: 'Population Metrics by Planning District (CSV) '
  url: https://hub.arcgis.com/api/v3/datasets/2f9dfe2fc8ef47be9dcd2fcba96ab9cd_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: '2010 to current available year '
  format: SHP
  name: Population Metrics by Planning District (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/2f9dfe2fc8ef47be9dcd2fcba96ab9cd_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: 2010 to current available year
  format: GeoJSON
  name: 'Pop. Metrics by Planning District (GeoJSON)  '
  url: https://hub.arcgis.com/api/v3/datasets/2f9dfe2fc8ef47be9dcd2fcba96ab9cd_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: '2010 to current available year '
  format: API
  name: 'Population Metrics by Planning District (API) '
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/Vital_Population_PD/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: Population Metrics by Planning District (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/61c23fb963d616001ef54695/representationdetails/61eb2101c75abc001e61e85d/
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: 'Planning district'
  name: Population Metrics by Planning District (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_pd/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_pd/vital_population_pd.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: 'Planning district'
  name: Population Metrics by Planning District (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_pd/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_pd/vital_population_pd.pmtiles
- description: '2000 to current available year '
  format: CSV
  name: 'Population Metrics Citywide (CSV) '
  url: https://hub.arcgis.com/api/v3/datasets/d0ac67bb117b42f39614bad23525a13e_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: '2000 to current available year '
  format: API
  name: 'Population Metrics Citywide (API) '
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/Vital_Population_Cty/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: Population Metrics Citywide (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/61c23fb963d616001ef54695/representationdetails/61c24164febc66001e3b3871/
schema: philadelphia
source: ''
tags:
- Philadelphia Department of Public Health
- Vital statistics
time_period: null
title: Philadelphia Vital Statistics - Population Metrics
usage: null
---
