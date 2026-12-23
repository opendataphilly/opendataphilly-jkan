---
area_of_interest: City of Philadelphia
category:
- Public Safety
created: 2016-04-21
license: City of Philadelphia License
maintainer: null
maintainer_email: publicsafetygis@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "Police investigations of pedestrians and vehicles from the Philadelphia Police Department. Provides details related to the location of the investigation,
  type of investigation, demographics of the individual investigated, and the actions taken.\r\n\r\n**Please note that this is a large dataset and therefore
  CSV and SHP files might give an error when you try to download them. If possible, use the API link below, instead of CSV/SHP formats, to access the data. If you
  can't use the API and you have trouble downloading the full CSV or SHP files, we split up the datasets by year. Please be sure to download data for all of the
  years to see the full dataset. You can learn more about how to use the API at [Carto's SQL API site](https://carto.com/developers/sql-api/) and in the
   [Carto guide in the section on making calls to the API](https://carto.com/developers/sql-api/guides/making-calls/).**"
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: 2014-Present
  format: HTML
  name: About this dataset (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/571787614fc865407e3cf2b4/representationdetails/571787614fc865407e3cf2b8/
#- description: Guided tour of the data, contextualized with other datasets
#  format: HTML
#  name: Vehicle & Pedestrian Inv. (Map Journal)
#  url: https://philadelphia.maps.arcgis.com/apps/MapJournal/index.html?appid=d498be2dde18426193679f5e9ce0e6e5
- description: 'Interactive visualization of the data'
  format: HTML
  name: Vehicle & Pedestrian Inv. (Visualization)
  url: https://data.phila.gov/visualizations/vehicle-pedestrian-investigations/
- description: ''
  format: CSV
  name: All Years Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops.csv.gz
- description: ''
  format: GeoJSON
  name: All Years Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops.geojson.gz
- description: ''
  format: GDB
  name: All Years Vehicle & Pedestrian Inv. (File Geodatabase)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops.gdb.zip
- description: ''
  format: HTML
  name: Vehicle & Pedestrian Inv. (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#car_ped_stops
- description: ''
  format: CSV
  group: '2026'
  name: 2026 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2026.csv.gz
- description: ''
  format: GeoJSON
  group: '2026'
  name: 2026 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2026.geojson.gz
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2026'
  name: 2026 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2026/ppd_car_ped_stops.parquet
- description: Vector tiles for web maps, from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: PMTiles
  group: '2026'
  name: 2026 Vehicle & Pedestrian Inv. (PMTiles)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/ppd_car_ped_stops.pmtiles
- description: ''
  format: CSV
  group: '2025'
  name: 2025 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2025.csv.gz
- description: ''
  format: GeoJSON
  group: '2025'
  name: 2025 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2025.geojson.gz
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2025'
  name: 2025 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2025/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2024'
  name: 2024 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2024.csv.gz
- description: ''
  format: GeoJSON
  group: '2024'
  name: 2024 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2024.geojson.gz
- description: ''
  format: SHP
  group: '2024'
  name: 2024 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=SHP&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272024-01-01%27%20AND%20datetimeoccur%20%3C%20%272025-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2024'
  name: 2024 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2024/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2023'
  name: 2023 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2023.csv.gz
- description: ''
  format: GeoJSON
  group: '2023'
  name: 2023 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2023.geojson.gz
- description: ''
  format: SHP
  group: '2023'
  name: 2023 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=SHP&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272023-01-01%27%20AND%20datetimeoccur%20%3C%20%272024-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2023'
  name: 2023 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2023/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2022'
  name: 2022 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2022.csv.gz
- description: ''
  format: GeoJSON
  group: '2022'
  name: 2022 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2022.geojson.gz
- description: ''
  format: SHP
  group: '2022'
  name: 2022 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=SHP&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272022-01-01%27%20AND%20datetimeoccur%20%3C%20%272023-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2022'
  name: 2022 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2022/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2021'
  name: 2021 Vehicle & Pedestrian Inv.(CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2021.csv.gz
- description: ''
  format: GeoJSON
  group: '2021'
  name: 2021 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2021.geojson.gz
- description: ''
  format: SHP
  group: '2021'
  name: 2021 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=SHP&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272021-01-01%27%20AND%20datetimeoccur%20%3C%20%272022-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2021'
  name: 2021 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2021/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2020'
  name: 2020 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2020.csv.gz
- description: ''
  format: GeoJSON
  group: '2020'
  name: 2020 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2020.geojson.gz
- description: ''
  format: SHP
  group: '2020'
  name: 2020 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272020-01-01%27%20AND%20datetimeoccur%20%3C%20%272021-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2020'
  name: 2020 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2020/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2019'
  name: 2019 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2019.csv.gz
- description: ''
  format: GeoJSON
  group: '2019'
  name: 2019 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2019.geojson.gz
- description: ''
  format: SHP
  group: '2019'
  name: 2019 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272019-01-01%27%20AND%20datetimeoccur%20%3C%20%272020-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2019'
  name: 2019 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2019/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2018'
  name: 2018 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2018.csv.gz
- description: ''
  format: GeoJSON
  group: '2018'
  name: 2018 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2018.geojson.gz
- description: ''
  format: SHP
  group: '2018'
  name: 2018 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT%20*%20FROM%20car_ped_stops%20WHERE%20datetimeoccur%20%3E=%20%272018-01-01%27%20AND%20datetimeoccur%20%3C%20%272019-01-01%27
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2018'
  name: 2018 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2018/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2017'
  name: 2017 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2017.csv.gz
- description: ''
  format: GeoJSON
  group: '2017'
  name: 2017 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2017.geojson.gz
- description: ''
  format: SHP
  group: '2017'
  name: 2017 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM car_ped_stops WHERE datetimeoccur >= '2017-01-01' AND datetimeoccur < '2018-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2017'
  name: 2017 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2017/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2016'
  name: 2016 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2016.csv.gz
- description: ''
  format: GeoJSON
  group: '2016'
  name: 2016 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2016.geojson.gz
- description: ''
  format: SHP
  group: '2016'
  name: 2016 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM car_ped_stops WHERE datetimeoccur >= '2016-01-01' AND datetimeoccur < '2017-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2016'
  name: 2016 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2016/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2015'
  name: 2015 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2015.csv.gz
- description: ''
  format: GeoJSON
  group: '2015'
  name: 2015 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2015.geojson.gz
- description: ''
  format: SHP
  group: '2015'
  name: 2015 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM car_ped_stops WHERE datetimeoccur >= '2015-01-01' AND datetimeoccur < '2016-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2015'
  name: 2015 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2015/ppd_car_ped_stops.parquet
- description: ''
  format: CSV
  group: '2014'
  name: 2014 Vehicle & Pedestrian Inv. (CSV)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2014.csv.gz
- description: ''
  format: GeoJSON
  group: '2014'
  name: 2014 Vehicle & Pedestrian Inv. (GeoJSON)
  url: https://opendata-downloads.citygeo.phila.city/car_ped_stops_2014.geojson.gz
- description: ''
  format: SHP
  group: '2014'
  name: 2014 Vehicle & Pedestrian Inv. (SHP)
  url: https://phl.carto.com/api/v2/sql?filename=car_ped_stops&format=shp&skipfields=cartodb_id&q=SELECT
    * FROM car_ped_stops WHERE datetimeoccur >= '2014-01-01' AND datetimeoccur < '2015-01-01'
- description: Cloud-native GeoParquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: GeoParquet
  group: '2014'
  name: 2014 Vehicle & Pedestrian Inv. (GeoParquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2014/ppd_car_ped_stops.parquet
schema: philadelphia
source: ''
tags:
- Philadelphia Police Department
time_period: null
title: Vehicle & Pedestrian Investigations
usage: null
---
