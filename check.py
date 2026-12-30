"""Check every feed in feeds.yaml and rebuild status.json, feeds.opml and the README tables."""
import argparse
import calendar
import datetime as dt
import html
import json
import re
import statistics
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.sax.saxutils import quoteattr

import feedparser
import requests
import yaml

ROOT = Path(__file__).parent
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; korean-feeds; +https://github.com/zeroline00/korean-feeds)"}
CATEGORIES = {
    "tech": ("기술", "Tech"),
    "news": ("뉴스", "News"),
    "economy": ("경제", "Economy"),
    "gadget": ("전자기기", "Gadgets"),
    "game": ("게임", "Games"),
    "auto": ("자동차", "Cars"),
    "public": ("공공기관", "Public sector"),
}
STATES = {"ok": ("✅", "✅"), "stale": ("💤 갱신 멈춤", "💤 stale"), "blocked": ("🚫 차단", "🚫 blocked"),
          "empty": ("∅ 빈 피드", "∅ empty"), "down": ("❌ 없어짐", "❌ gone"),
          "unverified": ("🌏 자동 확인 불가", "🌏 unverified")}
# The checker runs outside Korea, so not reaching a feed proves nothing about the feed.
USABLE = ("ok", "unverified")
FLAGS = {"no_date": ("날짜 없음", "no dates"), "no_timezone": ("시간대 없음", "no timezone")}
KINDS = {"full": ("전문", "full text"), "summary": ("요약", "summary")}
STALE_DAYS = 90
FULL_TEXT_CHARS = 1000
FAIL_DAYS = 3
_TIMEZONE = re.compile(r"(?:[+-]\d{2}:?\d{2}|Z|GMT|UTC?|[ECMP][SD]T|KST)\s*$", re.I)


def _result(state, kind=None, flags=()):
    return {"state": state, "kind": kind, "flags": list(flags)}


def _text_length(entry):
    body = (entry.get("content") or [{}])[0].get("value") or entry.get("summary", "")
    return len(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]*>", " ", body))).strip())


def check_one(feed, get, now):
    response = None
    for _ in range(2):
        try:
            response = get(feed["url"], headers=HEADERS, timeout=(5, 15))
        except Exception:
            continue
        if response.status_code < 500:
            break
    if response is None:
        return _result("unverified")
    if response.status_code in (404, 410):
        return _result("down")
    if response.status_code != 200:
        return _result("unverified")

    parsed_feed = feedparser.parse(response.content)
    entries = parsed_feed.entries
    if not entries:
        # No feed format recognised: most likely a block or challenge page served as 200.
        return _result("empty" if parsed_feed.version else "unverified")

    dates, raw = [], []
    for e in entries:
        parsed = e.get("published_parsed") or e.get("updated_parsed")
        if parsed:
            dates.append(calendar.timegm(parsed))
            raw.append(e.get("published") or e.get("updated") or "")
    flags = []
    if not dates:
        flags.append("no_date")
    elif not all(_TIMEZONE.search(s) for s in raw):
        flags.append("no_timezone")

    state = "stale" if dates and now - max(dates) > STALE_DAYS * 86400 else "ok"
    kind = "full" if statistics.median(map(_text_length, entries)) >= FULL_TEXT_CHARS else "summary"
    return _result(state, kind, flags)


def update(prev, seen, today):
    """Turn one observation into the stored record.

    A recovery counts at once. Any change to a bad state needs FAIL_DAYS different days.
    """
    if prev is None:
        return {**seen, "since": today, "fails": 0, "fail_date": ""}
    record = dict(prev)
    record["kind"] = seen["kind"] or prev["kind"]
    if seen["kind"]:
        record["flags"] = seen["flags"]
    if seen["state"] in ("ok", prev["state"]):
        record.update(state=seen["state"], fails=0, fail_date="")
    elif prev["fail_date"] != today:
        record.update(fails=prev["fails"] + 1, fail_date=today)
        if record["fails"] >= FAIL_DAYS:
            record.update(state=seen["state"], fails=0, fail_date="")
    if record["state"] != prev["state"]:
        record["since"] = today
    return record


def render_opml(feeds, status):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<opml version="2.0">',
             "  <head><title>korean-feeds</title></head>", "  <body>"]
    for key, (name, _) in CATEGORIES.items():
        group = [f for f in feeds if f["category"] == key and status.get(f["url"], {}).get("state") in USABLE]
        if not group:
            continue
        lines.append(f"    <outline text={quoteattr(name)} title={quoteattr(name)}>")
        lines += [f'      <outline type="rss" text={quoteattr(f["name"])} title={quoteattr(f["name"])} '
                  f'xmlUrl={quoteattr(f["url"])} htmlUrl={quoteattr(f["site"])}/>' for f in group]
        lines.append("    </outline>")
    lines += ["  </body>", "</opml>", ""]
    return "\n".join(lines)


def render_table(feeds, status, lang):
    i = 0 if lang == "ko" else 1
    head = ("이름", "RSS", "상태", "본문", "비고") if i == 0 else ("Name", "Feed", "Status", "Content", "Notes")
    ok = sum(status.get(f["url"], {}).get("state") == "ok" for f in feeds)
    unseen = sum(status.get(f["url"], {}).get("state") == "unverified" for f in feeds)
    summary = f"{len(feeds)}개 중 {ok}개 정상" if i == 0 else f"{ok} of {len(feeds)} feeds working"
    if unseen:
        summary += f", {unseen}개 자동 확인 불가" if i == 0 else f", {unseen} unverified"
    out = [f"**{summary}**"]
    for key, names in CATEGORIES.items():
        group = [f for f in feeds if f["category"] == key]
        if not group:
            continue
        out += ["", f"### {names[i]}", "", "| " + " | ".join(head) + " |", "|---|---|---|---|---|"]
        for f in group:
            s = status.get(f["url"])
            state = STATES[s["state"]][i] if s else "—"
            kind = KINDS[s["kind"]][i] if s and s["kind"] else "—"
            notes = [FLAGS[x][i] for x in (s["flags"] if s else [])]
            if i == 0 and f.get("note"):
                notes.append(f["note"])
            cells = [f"[{f['name']}]({f['site']})", f"[RSS]({f['url']})", state, kind, ", ".join(notes)]
            out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    return "\n".join(out)


def splice(text, block):
    pattern = re.compile(r"(<!-- feeds:start -->\n).*?(<!-- feeds:end -->)", re.S)
    if not pattern.search(text):
        raise ValueError("feeds:start / feeds:end markers not found")
    return pattern.sub(lambda m: f"{m.group(1)}{block}\n{m.group(2)}", text)


def validate(feeds, dead):
    errors, seen = [], set()
    dead_urls = {d["url"] for d in dead}
    for f in feeds:
        label = f.get("name") or f.get("url") or "?"
        errors += [f"{label}: {k} 없음" for k in ("name", "url", "site", "category") if not f.get(k)]
        if f.get("category") and f["category"] not in CATEGORIES:
            errors.append(f"{label}: 모르는 category '{f['category']}'")
        for k in ("url", "site"):
            if f.get(k) and not f[k].startswith(("https://", "http://")):
                errors.append(f"{label}: {k} 는 http(s) 주소여야 함")
        url = f.get("url")
        if url in seen:
            errors.append(f"{label}: 중복 url")
        if url in dead_urls:
            errors.append(f"{label}: dead.yaml 에 있는 url")
        seen.add(url)
    return errors


def _load(name, default):
    path = ROOT / name
    if not path.exists():
        return default
    text = path.read_text(encoding="utf-8")
    return (json.loads(text) if name.endswith(".json") else yaml.safe_load(text)) or default


def _probe(feeds):
    now = time.time()
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(lambda f: check_one(f, requests.get, now), feeds))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="check and print, write nothing")
    parser.add_argument("--validate", action="store_true", help="only check the yaml files (no network)")
    parser.add_argument("--new-since", metavar="FILE", help="check only feeds missing from this older feeds.yaml")
    args = parser.parse_args(argv)

    feeds = _load("feeds.yaml", [])
    errors = validate(feeds, _load("dead.yaml", []))
    if errors:
        print("\n".join(errors))
        return 1
    if args.validate:
        print(f"{len(feeds)} feeds, no problems")
        return 0

    if args.new_since:
        old = {f["url"] for f in yaml.safe_load(Path(args.new_since).read_text(encoding="utf-8")) or []}
        new = [f for f in feeds if f["url"] not in old]
        bad = 0
        for f, seen in zip(new, _probe(new)):
            print(f"{seen['state']:8} {f['name']} {f['url']}")
            bad += seen["state"] not in USABLE
        print(f"{len(new)} new feeds, {bad} failing")
        return 1 if bad else 0

    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    previous = _load("status.json", {}).get("feeds", {})
    status = {}
    for f, seen in zip(feeds, _probe(feeds)):
        status[f["url"]] = update(previous.get(f["url"]), seen, today)
        if seen["state"] != "ok" or args.dry_run:
            print(f"{seen['state']:8} {seen['kind'] or '-':7} {','.join(seen['flags']) or '-':11} {f['name']}")
    print(f"{sum(s['state'] == 'ok' for s in status.values())}/{len(feeds)} ok")
    if args.dry_run:
        return 0

    # "month" changes monthly so the scheduled workflow is never idle long enough to be disabled.
    data = {"month": today[:7], "feeds": status}
    (ROOT / "status.json").write_text(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (ROOT / "feeds.opml").write_text(render_opml(feeds, status), encoding="utf-8")
    for name, lang in (("README.md", "ko"), ("README.en.md", "en")):
        path = ROOT / name
        path.write_text(splice(path.read_text(encoding="utf-8"), render_table(feeds, status, lang)), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
