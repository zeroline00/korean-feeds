import time
import xml.etree.ElementTree as ET

import check

NOW = 1_800_000_000
FEED = {"name": "예시 & 블로그", "url": "https://a.example/rss?x=1&y=2", "site": "https://a.example", "category": "tech"}


def rss(*dates, body="본문"):
    items = "".join(
        f"<item><title>t{i}</title><description>{body}</description>{f'<pubDate>{d}</pubDate>' if d else ''}</item>"
        for i, d in enumerate(dates))
    return f'<?xml version="1.0"?><rss version="2.0"><channel><title>c</title>{items}</channel></rss>'.encode()


def rfc(days_ago):
    return time.strftime("%a, %d %b %Y %H:%M:%S +0000", time.gmtime(NOW - days_ago * 86400))


class Res:
    def __init__(self, code, content=b""):
        self.status_code, self.content = code, content


def observe(*responses):
    queue = list(responses)

    def get(url, **kw):
        r = queue.pop(0)
        if isinstance(r, Exception):
            raise r
        return r

    return check.check_one(FEED, get, NOW)


def test_recent_feed_is_ok():
    r = observe(Res(200, rss(rfc(1))))
    assert (r["state"], r["kind"], r["flags"]) == ("ok", "summary", [])


def test_long_body_counts_as_full_text():
    assert observe(Res(200, rss(rfc(1), body="가" * 1500)))["kind"] == "full"


def test_html_tags_do_not_count_as_text():
    body = "&lt;p class='" + "x" * 2000 + "'&gt;짧다&lt;/p&gt;"
    assert observe(Res(200, rss(rfc(1), body=body)))["kind"] == "summary"


def test_newest_post_older_than_90_days_is_stale():
    assert observe(Res(200, rss(rfc(91), rfc(200))))["state"] == "stale"


def test_missing_dates_are_flagged_not_failed():
    r = observe(Res(200, rss(None)))
    assert (r["state"], r["flags"]) == ("ok", ["no_date"])


def test_date_without_timezone_is_flagged():
    naive = time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime(NOW - 86400))
    assert observe(Res(200, rss(naive)))["flags"] == ["no_timezone"]


def test_empty_and_missing_feeds_are_failures():
    assert observe(Res(200, rss()))["state"] == "empty"
    assert observe(Res(404))["state"] == "down"
    assert observe(Res(410))["state"] == "down"


def test_refused_or_unreachable_is_unverified_not_failed():
    for code in (401, 403, 429, 500, 503):
        assert observe(Res(code), Res(code))["state"] == "unverified", code
    assert observe(TimeoutError(), TimeoutError())["state"] == "unverified"


def test_challenge_page_instead_of_feed_is_unverified():
    assert observe(Res(200, b"<html><body>checking your browser</body></html>"))["state"] == "unverified"


def test_network_error_is_retried_once():
    assert observe(TimeoutError(), Res(200, rss(rfc(1))))["state"] == "ok"


def step(prev, state, day):
    return check.update(prev, {"state": state, "kind": "summary", "flags": []}, day)


def test_state_changes_only_after_three_different_days():
    s = step(None, "ok", "d1")
    s = step(s, "down", "d2")
    s = step(s, "down", "d2")
    s = step(s, "down", "d2")
    assert s["state"] == "ok"
    s = step(s, "down", "d3")
    assert s["state"] == "ok"
    s = step(s, "down", "d4")
    assert (s["state"], s["since"]) == ("down", "d4")


def test_recovery_is_immediate_and_resets_count():
    s = step(step(step(None, "ok", "d1"), "down", "d2"), "ok", "d3")
    assert (s["state"], s["fails"]) == ("ok", 0)


def test_new_feed_takes_first_observation():
    assert step(None, "unverified", "d1")["state"] == "unverified"


def test_failure_keeps_last_known_kind():
    s = check.update(None, {"state": "ok", "kind": "full", "flags": []}, "d1")
    assert check.update(s, {"state": "down", "kind": None, "flags": []}, "d2")["kind"] == "full"


UNSEEN_STATE = {"state": "unverified", "kind": None, "flags": [], "since": "d", "fails": 0, "fail_date": ""}
DEAD_STATE = {"state": "down", "kind": None, "flags": [], "since": "d", "fails": 3, "fail_date": "d"}
OK_STATE = {"state": "ok", "kind": "full", "flags": [], "since": "d", "fails": 0, "fail_date": ""}
OTHER = {**FEED, "name": "죽은", "url": "https://b.example/rss"}


def test_opml_is_valid_xml_and_lists_only_ok_feeds():
    xml = check.render_opml([FEED, OTHER], {FEED["url"]: OK_STATE, OTHER["url"]: DEAD_STATE})
    urls = [o.get("xmlUrl") for o in ET.fromstring(xml).iter("outline") if o.get("xmlUrl")]
    assert urls == [FEED["url"]]


def test_table_replaces_only_marked_section():
    readme = "앞\n<!-- feeds:start -->\n옛\n<!-- feeds:end -->\n뒤\n"
    out = check.splice(readme, check.render_table([FEED], {FEED["url"]: OK_STATE}, "ko"))
    assert out.startswith("앞\n") and out.endswith("뒤\n")
    assert "옛" not in out and FEED["url"] in out


def test_pipe_in_name_does_not_break_table():
    table = check.render_table([{**FEED, "name": "a|b"}], {FEED["url"]: OK_STATE}, "ko")
    assert "a\\|b" in table


def test_validate_reports_bad_entries():
    assert check.validate([FEED], []) == []
    errors = check.validate([FEED, FEED, {"name": "x", "url": "ftp://x", "category": "nope"}], [])
    text = " ".join(errors)
    assert "중복" in text and "category" in text and "http" in text and "site" in text


def test_validate_rejects_url_listed_as_dead():
    assert check.validate([FEED], [{"name": "a", "url": FEED["url"], "reason": "r", "checked": "d"}])


def test_empty_section_is_filled():
    empty = "<!-- feeds:start -->\n<!-- feeds:end -->\n"
    once = check.splice(empty, "표")
    assert once == "<!-- feeds:start -->\n표\n<!-- feeds:end -->\n"
    assert check.splice(once, "표") == once


def test_change_between_two_bad_states_also_needs_three_days():
    s = step(None, "stale", "d1")
    s = step(s, "unverified", "d2")
    s = step(s, "unverified", "d3")
    assert s["state"] == "stale"
    s = step(s, "unverified", "d4")
    assert (s["state"], s["since"], s["fails"]) == ("unverified", "d4", 0)


def test_unchanged_bad_state_leaves_record_untouched():
    s = step(None, "stale", "d1")
    assert step(s, "stale", "d2") == s


def test_unverified_feed_stays_in_opml():
    xml = check.render_opml([FEED, OTHER], {FEED["url"]: UNSEEN_STATE, OTHER["url"]: DEAD_STATE})
    assert [o.get("xmlUrl") for o in ET.fromstring(xml).iter("outline") if o.get("xmlUrl")] == [FEED["url"]]


def test_new_feed_that_cannot_be_reached_passes_pr_check(tmp_path, monkeypatch, capsys):
    (tmp_path / "feeds.yaml").write_text(
        "- {name: a, url: 'https://a.example/rss', site: 'https://a.example', category: tech}\n", encoding="utf-8")
    (tmp_path / "old.yaml").write_text("[]", encoding="utf-8")
    monkeypatch.setattr(check, "ROOT", tmp_path)
    for code, expected in ((403, 0), (404, 1)):
        monkeypatch.setattr(check.requests, "get", lambda url, code=code, **kw: Res(code))
        assert check.main(["--new-since", str(tmp_path / "old.yaml")]) == expected
