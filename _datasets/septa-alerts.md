+++
area_of_interest = "Southeast Pennsylvania"
category = ["Transportation"]
created = "2014-12-08"
license = "SEPTA License"
maintainer = "SEPTA Planning Division"
maintainer_email = "planning@septa.org"
maintainer_link = "https://wwww.septa.org/open-data/"
metadata_modified = "2026-12-13"
modified = "R/P1D"
notes = "Provides access to SEPTA travel alerts via an API. All travel alerts can be viewed at https://www3.septa.org/api/Alerts/.<br> <br> To retrieve travel alerts for a specific route or line, add the parameter: route/line name to the URL.<br> <br>Example: https://www3.septa.org/api/Alerts/index.php?routes=bus_route_33 <br> <br>The API endpoint at get_alert_data.php provides more verbose messages for either the whole system or a single route <br>Example: https://www3.septa.org/api/Alerts/get_alert_data.php?route_id=bus_route_33"
organization = "SEPTA"
schema = "philadelphia"
slug = "septa-alerts"
tags = ["SEPTA", "public transit", "alerts"]
title = "SEPTA Alerts"
usage = "Public Use"

[[resources]]
description = "can return all alerts in SEPTA system or alerts for a specific route"
format = "JSON"
name = "SEPTA Travel Alerts API with no message"
url = "https://www3.septa.org/api/Alerts/index.php"

[[resources]]
description = ""
format = "JSON"
name = "SEPTA Travel Alerts API with full messages"
url = "https://www3.septa.org/api/Alerts/get_alert_data.php"
+++


