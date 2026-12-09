"""Where the Sawweeli apps are watched (domain swap, 2026-12-09): Sawweeli Trips is at sawweelitrips.empowertours.xyz, and
sawweeli.empowertours.xyz is the hub. The hub entries stay on its old address sawweeli-agent.empowertours.xyz, which keeps answering."""
import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
TRIPS, HUB_NEW = "sawweelitrips.empowertours.xyz", "sawweeli.empowertours.xyz"


def host(u):
    return urlparse(u).hostname


class SawweeliDomains(unittest.TestCase):
    def test_trips_health_check_is_on_the_trips_domain(self):
        checks = json.loads((ROOT / "checks.json").read_text())
        rows = checks["apps"] if isinstance(checks, dict) and "apps" in checks else checks
        trips = [c for c in rows if c.get("app") == "sawweeli-trips"]
        self.assertEqual(len(trips), 1)
        self.assertEqual(host(trips[0]["url"]), TRIPS)

    def test_trips_source_watch_is_on_the_trips_domain(self):
        cfg = json.loads((ROOT / "source-watch.json").read_text())
        rows = cfg["apps"] if isinstance(cfg, dict) and "apps" in cfg else cfg
        trips = [a for a in rows if a.get("app") == "trips"]
        self.assertEqual(len(trips), 1)
        self.assertEqual(host(trips[0]["manifest"]), TRIPS)
        self.assertEqual(host(trips[0]["verify"]), TRIPS)

    def test_nothing_but_the_hub_uses_the_hubs_new_address(self):
        # sawweeli.empowertours.xyz was Trips until the swap: a watched Trips entry left on it would now watch the hub.
        for name in ("checks.json", "source-watch.json"):
            text = (ROOT / name).read_text()
            self.assertNotIn(f"//{HUB_NEW}", text, name)


if __name__ == "__main__":
    unittest.main()
