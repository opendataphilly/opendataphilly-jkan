---
area_of_interest: City of Philadelphia
category:
- Elections / Politics
created: null
license: City of Philadelphia License
maintainer: City Commissioner's Office
maintainer_email: vote@phila.gov
maintainer_link: null
maintainer_phone: null
notes: "The current dataset captures voter registration counts and voter 'turnout', or the percentage of registered voters who voted in each election, since 2015.
  The data is aggregated at various levels including the political precinct (division), political ward, and city-wide and shows results for different elections (primary, general,
  special). Historical releases of this data prior to 2015 were separate datasets, one for voter turnout and one for voter registration."
metadata_modified: 2026-12-22
modified: null
organization: City of Philadelphia
resources:
- description: 'This data is aggregated city-wide from 2015 to the current available year.'
  format: CSV
  name: City-wide Election Turnout & Registration (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/c768d2802da940c8b631d8e4ef9f403b_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: 'This data is aggregated city-wide from 2015 to the current available year.'
  format: API
  name: Current Citywide Election Turnout & Registration (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/election_turnout_city/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Current Citywide Election Turnout & Registration (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/6633fd84caf00b00299deb53/representationdetails/663407e3caf00b00299e4553/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Citywide'
  name: Current Citywide Election Turnout & Registration (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_city/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_city/election_turnout_city.parquet
- description: 'This data is aggregated at the political ward level from 2015 to the current available year.'
  format: CSV
  name: Current Wards Election Turnout & Registration (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/e864188e5aa54aeb9b1406b4e2e2505d_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: 'This data is aggregated at the political ward level from 2015 to the current available year.'
  format: API
  name: Current Wards Election Turnout & Registration (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/election_turnout_ward/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Current Wards Election Turnout & Registration (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/6633fd84caf00b00299deb53/representationdetails/663408552495ad00292706b3/
- description: 'This data is aggregated at the political ward level and displays the Top 5 and Bottom 5 political wards by turnout for each election from 2015 to the current available year.'
  format: CSV
  name: Current Wards Rank Election Turnout & Registration (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/51f9f31165464025b399a2f98d0c2f4f_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: 'This data is aggregated at the political ward level and displays the Top 5 and Bottom 5 political wards by turnout for each election from 2015 to the current available year.'
  format: API
  name: Current Wards Rank Election Turnout & Registration (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/election_turnout_ward_rank_5/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Current Wards Rank Election Turnout & Registration (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/6633fd84caf00b00299deb53/representationdetails/663408811fe0bf00284a7c70/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Ward'
  name: Current Wards Election Turnout & Registration (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_ward/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_ward/election_turnout_ward.parquet
- description: 'This data is aggregated at the political division (aka precinct) level from 2015 to the current available year.'
  format: CSV
  name: Current Precinct Election Turnout & Registration (CSV)
  url: https://hub.arcgis.com/api/v3/datasets/218a797676f74ee694dc7a49e5360870_0/downloads/data?format=csv&spatialRefId=3857&where=1%3D1
- description: 'This data is aggregated at the political division (aka precinct) level from 2015 to the current available year.'
  format: API
  name: Current Precinct Election Turnout & Registration (API)
  url: https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/election_turnout_division/FeatureServer/0/query?outFields=*&where=1%3D1
- description: ''
  format: HTML
  name: Current Precinct Election Turnout & Registration (Metadata)
  url: https://metadata.phila.gov/index.html#home/datasetdetails/6633fd84caf00b00299deb53/representationdetails/66340816d6478f0028e18ab7/
- description: ''
  format: CSV
  name: 2014 Voter Registry General (CSV)
  url: https://phl.carto.com/api/v2/sql?q=select+*+from+qualified_voter_listing_2014_general_election&format=csv&filename=qualified_voter_listing_2014_general_election&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: API
  name: 2014 Voter Registry General (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#qualified_voter_listing_2014_general_election
- description: ''
  format: HTML
  name: 2014 Voter Registry (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543868620583086178c4f83/
- description: ''
  format: CSV
  name: 2014 Voter Turnout General Election (CSV)
  url: https://phl.carto.com/api/v2/sql?q=select+*+from+voter_turnout_general_election_2014&format=csv&filename=voter_turnout_general_election_2014&skipfields=cartodb_id,the_geom,the_geom_webmercator
- description: ''
  format: API
  name: 2014 Voter Turnout General Election (API)
  url: https://cityofphiladelphia.github.io/carto-api-explorer/#voter_turnout_general_election_2014
- description: ''
  format: HTML
  name: 2014 Voter Turnout General (Metadata)
  url: https://metadata.phila.gov/#home/datasetdetails/5543868120583086178c4f73/representationdetails/55438acf9b989a05172d0d82/
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Top and bottom wards'
  name: Voter Election Registration and Turnout - Top and bottom wards (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_ward_rank_5/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_ward_rank_5/election_turnout_ward_rank_5.parquet
- description: Cloud-native Parquet copy for analysis (e.g. DuckDB), from the OpenDataPhilly Portolan catalog on Source Cooperative
  format: Parquet
  group: 'Division'
  name: Voter Election Registration and Turnout - Division (Parquet)
  portolan: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_division/collection.json
  url: https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_turnout_division/election_turnout_division.parquet
schema: philadelphia
source: ''
tags:
- City Commissioners
- Voter Registration
- Voter Turnout
time_period: null
title: Voter Election Registration and Turnout
usage: null
---
