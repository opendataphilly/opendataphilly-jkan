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
notes: "Vital Statistics tables that contain aggregate metrics on the mortality (deaths)\
  \ of Philadelphia residents. Included in these datasets are mortality  metrics by\
  \ planning district or citywide. You can find [natality (births) metrics](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-natality-births),\
  \ and [social determinants of health metrics](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh)\
  \ at the city and planning district levels of geography as well. [Population metrics](https://www.opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics)\
  \ are provided at the city, planning district, and census tract levels of geography.\
  \ Please refer to [this technical notes document](https://metadata.phila.gov/index.html#home/datasetdetails/61c23fb963d616001ef54695/)\
  \ to access detailed technical notes and variable definitions.\r\n\r\n"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: Interactive maps and charts of vital statistics and trends in natality (births), mortality (deaths), and population for Philadelphia residents.
  format: HTML
  name: PhilaStats Dashboard (Visualization)
  url: https://philadelphiapublichealth.shinyapps.io/philastats/
- description: '2012 to current available year '
  format: CSV
  name: Mortality by Planning District (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/f2f78582a66e441aa6fa5b900c63a9cb_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: '2012 to current available year '
  format: SHP
  name: Mortality by Planning District (SHP)
  url: https://hub.arcgis.com/api/v3/datasets/f2f78582a66e441aa6fa5b900c63a9cb_0/downloads/data?format=shp&spatialRefId=3857&where=1%3D1
- description: '2012 to current available year '
  format: GeoJSON
  name: Mortality by Planning District (GeoJSON)
  url: https://hub.arcgis.com/api/v3/datasets/f2f78582a66e441aa6fa5b900c63a9cb_0/downloads/data?format=geojson&spatialRefId=4326&where=1%3D1
- description: '2012 to current available year '
  format: API
  name: Mortality by Planning District (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/Vital_Mortality_PD/FeatureServer/0/query?where=1%3D1
- description: "\r\n"
  format: HTML
  name: Mortality by Planning District (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/61c23fb963d616001ef54695/representationdetails/61c2413b499c45001e4561c6/?view_287_per_page=25&view_287_page=1
- description: 2012 to current available year
  format: CSV
  name: Mortality Citywide (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/4c044d0534634a83b6ff2e9b8d33824e_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: 2012 to current available year
  format: API
  name: Mortality Citywide (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/ArcGIS/rest/services/Vital_Mortality_Cty/FeatureServer/0/query?where=1%3D1
- description: ''
  format: HTML
  name: 'Mortality Citywide (Metadata) '
  url: https://metadata.phila.gov/#home/datasetdetails/61c23fb963d616001ef54695/representationdetails/61c240e7499c45001e456169/?view_287_per_page=25&view_287_page=1
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  name: Philadelphia Vital Statistics - Mortality (Deaths) (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_mortality_pd/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_mortality_pd/vital_mortality_pd.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  name: Philadelphia Vital Statistics - Mortality (Deaths) (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_mortality_pd/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_mortality_pd/vital_mortality_pd.pmtiles
schema: philadelphia
source: ''
tags:
- Philadelphia Department of Public Health
- Vital statistics
- equity
time_period: null
title: Philadelphia Vital Statistics - Mortality (Deaths)
usage: null
---
