"""The year comes from the question, not from a constant. Rehearsal for a second year of data.

The second year here is INVENTED: 2026's rules, with one made-up holiday on Monday 4 January 2027. It exists in memory or
on a loopback server inside a test. It is not a statement about any exchange's 2027 holidays.

When real 2027 data is bundled, move BASE, NEXT and the dates on by one year.

Real 2027 data is bundled from 1.8.3. These tests keep their rehearsal by running on the one-year dataset that
1.8.2 bundled (tests/fixtures/dataset_2026_12_03, dataset 2026.12.03.1) instead of the package data, so "a year
without data" and "a second year published later" still mean 2027 here. tests/test_2027_calendar.py checks
the real 2027 data."""
import copy
import functools
import hashlib
import http.server
import json
import os
import shutil
import threading
import time as _time
import warnings
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

import aion_indian_market_calendar as pkg
from aion_indian_market_calendar import IndiaMarketCalendar, calendar, get_expiry_day, live_overrides, microstructure, store

BASE, NEXT = 2026, 2027
DATA = Path(__file__).parent / "fixtures" / "dataset_2026_12_03"   # the 1.8.2 bundle: 2026 only
HOLIDAY = "2027-01-04"                                   # invented
MIDNIGHT = "2027-01-01T00:00:00+05:30"
JAN5 = "2027-01-05T10:00:00+05:30"


def clear():
    pkg._bundled_calendar.cache_clear()
    microstructure._calendar.cache_clear()


def holiday(base: dict, market: str, day: str) -> dict:
    """An invented holiday of one segment, shaped like the real records."""
    model = next(e for e in base["events"] if e["id"].startswith("NSE_EQUITY_HOLIDAY_"))
    return dict(copy.deepcopy(model), id=f"{market}_INVENTED_{day.replace('-', '')}", name="Invented test holiday",
                applies_to=[market], start=f"{day}T00:00:00+05:30", end=f"{day}T23:59:59+05:30")


def invented(base: dict) -> dict:
    fake = copy.deepcopy(base)
    fake["range"] = {"start": f"{NEXT}-01-01", "end": f"{NEXT}-12-31"}
    fake["events"] = [holiday(base, market, HOLIDAY)
                      for market in ("NSE_EQUITY", "NSE_EQUITY_DERIVATIVES", "NSE_CURRENCY_DERIVATIVES")]
    return fake


@pytest.fixture(autouse=True)
def fresh(monkeypatch, tmp_path):
    """The bundled data only, an empty private cache, no network."""
    monkeypatch.setenv("AION_IN_CALENDAR_OFFLINE", "1")
    monkeypatch.setattr(store, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(store, "BUNDLED_DIR", DATA)
    for key, value in {"loaded": False, "data": {}, "source": "none", "warned": set(), "directory": None, "manifest": {},
                       "identity": None, "signature": None, "last_sync": 0.0, "last_attempt": 0.0, "last_refresh": None}.items():
        monkeypatch.setitem(store._state, key, value)
    clear()
    yield
    clear()


@pytest.fixture
def two_years(monkeypatch):
    real = store.load()[BASE]
    both = {BASE: real, NEXT: invented(real)}
    monkeypatch.setattr(store, "load", lambda: both)
    clear()
    return both


def at_clock(monkeypatch, iso: str) -> None:
    """Every module's datetime.now() answers *iso*; real datetimes still count as datetimes."""
    moment = datetime.fromisoformat(iso)

    class Meta(type):
        def __instancecheck__(cls, value):
            return isinstance(value, datetime)

    class Clock(datetime, metaclass=Meta):
        @classmethod
        def now(cls, tz=None):
            return moment.astimezone(tz) if tz else moment.astimezone(timezone.utc).replace(tzinfo=None)

    for module in (pkg, calendar, microstructure, store):
        monkeypatch.setattr(module, "datetime", Clock)


# Every public question, asked with no date (the clock) and about a date.
CLOCK_QUESTIONS = {
    "is_market_open": lambda: pkg.is_market_open("NSE"),
    "is_continuous_trading": lambda: pkg.is_continuous_trading("NSE"),
    "next_trading_day": lambda: pkg.next_trading_day("NSE"),
    "get_market_phase": lambda: pkg.get_market_phase(),
    "get_expiry_day": lambda: get_expiry_day("NIFTY"),
    "settlement_holidays": lambda: pkg.settlement_holidays(),
    "IndiaMarketCalendar().is_market_open": lambda: IndiaMarketCalendar().is_market_open(),
    "IndiaMarketCalendar().is_continuous_trading": lambda: IndiaMarketCalendar().is_continuous_trading(),
    "IndiaMarketCalendar().next_trading_day": lambda: IndiaMarketCalendar().next_trading_day(),
    "bundled().next_trading_day": lambda: IndiaMarketCalendar.bundled().next_trading_day(),
}
DATE_QUESTIONS = {
    "is_market_open": lambda at: pkg.is_market_open("NSE", at),
    "is_continuous_trading": lambda at: pkg.is_continuous_trading("NSE", at),
    "next_trading_day": lambda at: pkg.next_trading_day("NSE", at),
    "is_trading_day": lambda at: pkg.is_trading_day(at),
    "is_settlement_day": lambda at: pkg.is_settlement_day(at),
    "get_market_phase": lambda at: pkg.get_market_phase(at),
    "muhurat_session": lambda at: pkg.muhurat_session(at),
    "is_muhurat_trading": lambda at: pkg.is_muhurat_trading(at),
    "get_expiry_day": lambda at: get_expiry_day("SENSEX", at),
    "settlement_holidays": lambda at: pkg.settlement_holidays(NEXT),
}
METHODS = ("is_trading_day", "get_session", "active_sessions", "is_market_open", "is_continuous_trading",
           "closing_auction_session", "next_trading_day")


# ---------------------------------------------------------------- one year loaded: refuse, never guess
@pytest.mark.parametrize("name", CLOCK_QUESTIONS)
def test_at_midnight_of_the_new_year_the_clock_questions_refuse(name, monkeypatch):
    at_clock(monkeypatch, "2026-12-31T23:59:59+05:30")
    if name != "get_expiry_day":                         # the next expiry is already in the new year
        CLOCK_QUESTIONS[name]()
    at_clock(monkeypatch, MIDNIGHT)
    with pytest.raises(ValueError):
        CLOCK_QUESTIONS[name]()


@pytest.mark.parametrize("at", [MIDNIGHT, "2026-12-31T18:30:00Z", "2027-01-01", JAN5])
@pytest.mark.parametrize("name", DATE_QUESTIONS)
def test_a_date_in_a_year_without_data_is_refused(name, at):
    with pytest.raises(ValueError):
        DATE_QUESTIONS[name](at)


@pytest.mark.parametrize("build", [IndiaMarketCalendar, IndiaMarketCalendar.bundled, lambda: IndiaMarketCalendar.bundled(BASE)])
def test_every_calendar_method_refuses_a_year_without_data(build):
    cal = build()
    for method in METHODS:
        with pytest.raises(ValueError):
            getattr(cal, method)(MIDNIGHT)
    with pytest.raises(ValueError):
        cal.holidays(year=NEXT)
    assert not cal.covers(date(NEXT, 1, 1))


def test_an_expiry_that_falls_in_a_year_without_data_is_refused():
    with pytest.raises(ValueError):
        get_expiry_day("NIFTY", "2026-12-30")


def test_a_missing_year_is_both_the_documented_and_the_earlier_exception():
    for kind in (ValueError, FileNotFoundError):
        with pytest.raises(kind, match=str(NEXT)):
            IndiaMarketCalendar.bundled(NEXT)


def test_an_empty_caller_calendar_is_not_replaced_by_the_bundled_one():
    with pytest.raises(ValueError):
        pkg.is_trading_day("2026-12-18", calendar=IndiaMarketCalendar.from_records([]))


# ---------------------------------------------------------------- two years loaded: answer
def test_default_year_is_the_current_year_when_it_is_loaded(two_years):
    assert store.default_year(date(2026, 12, 31)) == 2026
    assert store.default_year(date(2027, 1, 1)) == 2027
    assert store.default_year(date(2028, 1, 1)) == 2027


@pytest.mark.parametrize("name", CLOCK_QUESTIONS)
def test_at_midnight_with_the_new_year_loaded_the_clock_questions_answer(name, two_years, monkeypatch):
    at_clock(monkeypatch, MIDNIGHT)
    expected = {"get_market_phase": "CLOSED", "get_expiry_day": date(2027, 1, 5),
                "settlement_holidays": [date(2027, 1, 4)]}.get(name, date(2027, 1, 1) if "next" in name else False)
    assert CLOCK_QUESTIONS[name]() == expected


def test_helpers_take_the_year_from_the_date(two_years):
    assert pkg.is_market_open("NSE", JAN5)
    assert not pkg.is_market_open("NSE", f"{HOLIDAY}T10:00:00+05:30")
    assert pkg.is_continuous_trading("NSE", JAN5)
    assert pkg.is_market_open("NSE", "2026-12-18T10:00:00+05:30")
    for ask in DATE_QUESTIONS.values():
        ask(JAN5)


def test_next_trading_day_crosses_the_year_end(two_years):
    assert pkg.next_trading_day("NSE", "2027-01-01") == date(2027, 1, 1)
    assert IndiaMarketCalendar.bundled(2026).next_trading_day("2027-01-02") == date(2027, 1, 5)
    assert pkg.next_trading_day("NSE", "2027-01-02") == date(2027, 1, 5)


def test_next_trading_day_from_a_closed_last_day_of_the_year(two_years):
    old = two_years[2026]
    two_years[2026] = dict(old, events=old["events"] + [holiday(old, "NSE_EQUITY", "2026-12-31")])
    clear()
    assert pkg.next_trading_day("NSE", "2026-12-31") == date(2027, 1, 1)
    for cal in (IndiaMarketCalendar(), IndiaMarketCalendar.bundled(2026)):
        assert cal.next_trading_day("2026-12-31") == date(2027, 1, 1)


def test_expiry_after_the_year_end(two_years):
    assert get_expiry_day("NIFTY", "2026-12-30") == date(2027, 1, 5)
    assert get_expiry_day("NIFTY", "2026-12-30", calendar=IndiaMarketCalendar()) == date(2027, 1, 5)


@pytest.mark.parametrize("clock", ["2026-12-18T10:00:00+05:30", JAN5])
def test_a_calendar_built_without_a_year_answers_for_every_loaded_year(two_years, monkeypatch, clock):
    at_clock(monkeypatch, clock)
    for cal in (IndiaMarketCalendar(), IndiaMarketCalendar.bundled()):
        assert cal.covers(date(2026, 6, 1)) and cal.covers(date(2027, 6, 1)) and not cal.covers(date(2028, 1, 1))
        assert not cal.is_trading_day("2026-12-25") and cal.is_trading_day("2026-12-24")
        assert not cal.is_trading_day(HOLIDAY) and cal.is_trading_day("2027-01-05")
        assert cal.is_market_open(JAN5) and cal.is_market_open("2026-12-18T10:00:00+05:30")
        assert cal.is_continuous_trading(JAN5)
        assert cal.holidays(year=2027) == [date(2027, 1, 4)] and date(2026, 12, 25) in cal.holidays(year=2026)
        assert [e.name for e in cal.events_on(HOLIDAY)] == ["Invented test holiday"] * 3
        assert cal.events_on("2026-12-25")
        span = [e.start.date() for e in cal.between("2026-12-25", "2027-01-31")]
        assert span == sorted(span) and {d.year for d in span} == {2026, 2027}
        assert {e.start.year for e in cal.upcoming(as_of="2026-12-20")} == {2026, 2027}
        assert not pkg.is_settlement_day(HOLIDAY, calendar=cal) and pkg.get_market_phase(JAN5, calendar=cal) == "CONTINUOUS"
        with pytest.raises(ValueError):
            cal.is_trading_day("2028-01-03")


def test_lists_without_a_date_follow_the_clock(two_years, monkeypatch):
    at_clock(monkeypatch, JAN5)
    assert IndiaMarketCalendar().coverage_start == date(2027, 1, 1)
    assert microstructure.settlement_holidays() == microstructure.settlement_holidays(2027) == [date(2027, 1, 4)]
    assert live_overrides.known_holiday_names() == live_overrides.known_holiday_names(year=2027)


def test_a_moved_holiday_is_looked_up_in_the_year_of_its_new_date(two_years, tmp_path):
    result = live_overrides.apply_holiday_date_change(
        holiday_name="Invented test holiday", new_date="2027-01-06", live_path=tmp_path / "live.json", save=False)
    assert (result.old_date, result.new_date) == (date(2027, 1, 4), date(2027, 1, 6))


def test_an_explicit_year_still_wins(two_years):
    with pytest.raises(ValueError):
        pkg.is_market_open("NSE", JAN5, year=2026)
    with pytest.raises(ValueError):
        IndiaMarketCalendar.bundled(2026).is_market_open(JAN5)


def test_a_naive_clock_time_warns_once():
    with warnings.catch_warnings(record=True) as seen:
        warnings.simplefilter("always")
        pkg.is_market_open("NSE", "2026-12-18T10:00:00")
    assert len(seen) == 1


# ---------------------------------------------------------------- the real refresh path, over loopback HTTP
class Publisher:
    """The directory of a data host on 127.0.0.1, laid out as the public one is."""

    def __init__(self, directory: Path):
        self.directory = directory
        directory.mkdir()

    def publish(self, next_year: bool, *, minimum: str | None = None, tamper: bool = False) -> None:
        manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
        shutil.copyfile(DATA / f"holidays_{BASE}.json", self.directory / f"holidays_{BASE}.json")
        if next_year:
            name = f"holidays_{NEXT}.json"
            base = json.loads((DATA / f"holidays_{BASE}.json").read_text(encoding="utf-8"))
            body = json.dumps(invented(base)).encode("utf-8")
            manifest["files"][name] = hashlib.sha256(body).hexdigest()
            manifest["years"] = [BASE, NEXT]
            manifest["dataset_version"], manifest["last_updated"] = "2099.01.01", "2099-01-01T00:00:00+00:00"
            (self.directory / name).write_bytes(body.replace(b"Invented", b"Tampered", 1) if tamper else body)
        if minimum:
            manifest["minimum_client_version"] = minimum
        (self.directory / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


@pytest.fixture
def host(monkeypatch, tmp_path):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    publisher = Publisher(tmp_path / "host")
    publisher.publish(next_year=False)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(publisher.directory)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.delenv("AION_IN_CALENDAR_OFFLINE")
    monkeypatch.setattr(store, "REMOTE_BASE", f"http://127.0.0.1:{server.server_address[1]}")
    monkeypatch.setattr(store, "SYNC_INTERVAL_SECONDS", 0)
    monkeypatch.setattr(store, "RETRY_AFTER_FAILURE_SECONDS", 0)
    yield publisher
    server.shutdown()
    server.server_close()


def next_day() -> None:
    past = _time.time() - 25 * 3600
    os.utime(store.CACHE_DIR / ".last_check", (past, past))


def test_a_running_process_picks_up_a_published_year_without_a_new_release(host, monkeypatch):
    at_clock(monkeypatch, "2026-12-31T12:00:00+05:30")
    running = IndiaMarketCalendar()
    assert store.status()["last_refresh"]["result"] == "already current"
    assert pkg.is_market_open("NSE") and store.status()["years"] == [BASE]

    at_clock(monkeypatch, JAN5)
    questions = [lambda: running.is_market_open(), lambda: pkg.is_market_open("NSE"), lambda: running.is_trading_day(JAN5),
                 lambda: pkg.is_settlement_day(JAN5), lambda: pkg.next_trading_day("NSE"), lambda: get_expiry_day("NIFTY")]
    for ask in questions:
        with pytest.raises(ValueError):
            ask()

    host.publish(next_year=True, minimum=store.CLIENT_VERSION)
    with pytest.raises(ValueError):
        running.is_market_open()                         # checked today already: not due
    next_day()
    assert [ask() for ask in questions] == [True, True, True, True, date(2027, 1, 5), date(2027, 1, 5)]
    assert not running.is_trading_day(HOLIDAY) and not running.is_trading_day("2026-12-25")
    assert store.status()["years"] == [BASE, NEXT] and store.status()["source"] == "cache"


@pytest.mark.parametrize("fault, expected", [
    ({"tamper": True}, "verification failed: holidays_2027.json does not match its manifest hash"),
    ({"minimum": "99.0.0"}, "remote manifest refused: manifest needs a newer calendar client"),
])
def test_a_second_year_that_does_not_verify_is_not_adopted(host, fault, expected):
    running = IndiaMarketCalendar()
    host.publish(next_year=True, **fault)
    assert store.refresh(force=True) == expected
    assert store.status()["years"] == [BASE]
    assert running.is_trading_day("2026-12-24")
    with pytest.raises(ValueError):
        running.is_trading_day(JAN5)
