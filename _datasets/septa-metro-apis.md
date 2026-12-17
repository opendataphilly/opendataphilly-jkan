+++
area_of_interest = "Southeast Pennsylvania"
category = ["Transportation"]
created = "2020-01-01"
license = "SEPTA License"
maintainer = "SEPTA Planning Division"
maintainer_email = "planning@septa.org"
maintainer_link = "https://wwww.septa.org/open-data/"
metadata_modified = "2026-12-15"
modified = "R/PT1M"
notes = """
Trip data, stop lists, schedules, and KML geometry for SEPTA Metro routes. Rail lines (L1, B1, M1) have no onboard GPS — expect null coordinates. Trolley routes (T1-T5, G1, D1/D2) have partial GPS on surface segments.
Stop and Route IDs can be found at: https://opendataphilly.org/datasets/septa-routes-stops-locations/
Example: https://www3.septa.org/api/v2/trips/?route_id=L1
Trip IDs can be found from the GTFS-RT (see https://opendataphilly.org/datasets/septa-gtfs-alerts-updates/) """
organization = "SEPTA"
schema = "philadelphia"
slug = "septa-metro-apis"
source = "SEPTA"
tags = ["SEPTA", "public transit", "metro"]
time_period = "Real-time updates"
title = "SEPTA Metro APIs"
usage = "Public Use"

[[resources]]
description = "active trip locations for a Metro route (using L1 route as an example)"
format = "JSON"
name = "Metro Trips by Route API"
url = "https://www3.septa.org/api/v2/trips/?route_id=L1"

[[resources]]
description = "stop-time details for a specific trip (using an example GTFS-RT trip_id)"
format = "JSON"
name = "Metro Trip Update API"
url = "https://www3.septa.org/api/v2/trip-update/?trip_id=975530"

[[resources]]
description = "ordered stop list for a Metro route (using L1 route as an example)"
format = "JSON"
name = "Metro Stops by Route API"
url = "https://www3.septa.org/api/v2/stops/?route_id=L1"

[[resources]]
description = "scheduled arrivals for a stop on a given route (using L1 route and a stop_id as an example)"
format = "JSON"
name = "Metro Stop Schedule API"
url = "https://www3.septa.org/api/v2/stop-schedule/?route_id=L1&stop_id=32158"

[[resources]]
description = "KML geometry for a Metro route or trip (using L1 route as an example)"
format = "KML"
name = "Metro Route KML API"
url = "https://www3.septa.org/api/v2/kml/?route=L1&type=route"
+++


