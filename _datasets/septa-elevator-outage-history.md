---
area_of_interest: Southeast Pennsylvania
category:
- Transportation
created: 2026-11-30
license: SEPTA License
maintainer: Nico Meyering
maintainer_email: meyeringn@gmail.com
maintainer_link: https://meyeringn.github.io/philly-civic-data/
maintainer_phone: null
notes: A running history of elevator outages seen in SEPTA's public elevator outage feed,
  which shows current outages but keeps no history. Logging began on November 30, 2026. Each
  row is one outage, with the line, station, elevator, SEPTA's message to riders, and the
  first and last checks that saw it. Checks usually run hours apart, not continuously, so
  short outages can be missed and start and end times are approximate. For outages already
  under way when logging began, the real start is earlier. This is an independent record,
  not an official SEPTA dataset.
metadata_modified: 2026-12-22
modified: R/P1D
organization: Philly Civic Data Commons
resources:
- description: What each column means.
  format: HTML
  name: Data Dictionary (Metadata)
  url: https://github.com/meyeringn/philly-civic-data/blob/main/DATA_DICTIONARY.md
- description: One row per outage. Times are in UTC.
  format: CSV
  name: SEPTA Elevator Outage History (CSV)
  url: https://raw.githubusercontent.com/meyeringn/philly-civic-data/main/data/septa-elevator/outages.csv
- description: One row per daily check-in of the logger, so gaps in logging are visible.
  format: CSV
  name: Logging Check-ins (CSV)
  url: https://raw.githubusercontent.com/meyeringn/philly-civic-data/main/data/septa-elevator/coverage.csv
- description: The same history as a web page, in English and Spanish.
  format: HTML
  name: Elevator Watch (Application)
  url: https://meyeringn.github.io/uplift-transit/elevator-watch/
schema: philadelphia
source: https://www3.septa.org/api/elevator/index.php
tags:
- SEPTA
- public transit
- elevators
- accessibility
- disability
time_period: November 30, 2026 to present
title: SEPTA Elevator Outage History
usage: Compiled from SEPTA's public feed, so SEPTA's license terms apply. Please credit Nico Meyering for the outage history.
---
