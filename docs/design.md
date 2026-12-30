# Design

Goal: a list of Korean feeds that stays true without anyone maintaining it by hand.

Approach: data files (`feeds.yaml`), one script (`check.py`), a daily GitHub Actions job that commits results.
Rejected: a hand-kept awesome list (goes stale), a web service or API (something to operate).

- A worse status needs failures on 3 different days, so one bad night does not churn the table.
- `status.json` holds no timestamps that change daily; only real changes produce commits. A `month` field
  forces one commit a month, because GitHub disables schedules in idle repositories.
- Date problems are flagged from the raw date string, not from "date is in the future", which would flip daily.
- The checker runs outside Korea, so only the feed's own answers (404/410, empty, stale) count against it.
  Refusals, timeouts and server errors are "unverified" and stay in the OPML.
- Article pages are never fetched and no article titles or text are stored.
