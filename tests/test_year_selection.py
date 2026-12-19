"""The year comes from the question, not from a constant. Rehearsal for a second year of data.

The second year here is INVENTED and exists only in memory: 2026's rules, with one made-up holiday on Monday 4 January 2027.
It is not a statement about any exchange's 2027 holidays."""
import copy
from datetime import date, datetime

import pytest

import aion_indian_market_calendar as pkg
from aion_indian_market_calendar import IndiaMarketCalendar, get_expiry_day, live_overrides, microstructure, store

JAN5 = "2027-01-05T10:00:00+05:30"


def clear():
    pkg._bundled_calendar.cache_clear(); microstructure._calendar.cache_clear()


@pytest.fixture
def two_years(monkeypatch):
    real = store.load()[2026]
    fake = copy.deepcopy(real)
    fake["range"] = {"start": "2027-01-01", "end": "2027-12-31"}
    model = next(e for e in real["events"] if e["id"].startswith("NSE_EQUITY_HOLIDAY_"))
    fake["events"] = [dict(copy.deepcopy(model), id="NSE_HOLIDAY_20270104", name="Invented test holiday",
                           start="2027-01-04T00:00:00+05:30", end="2027-01-04T23:59:59+05:30")]
    both = {2026: real, 2027: fake}
    monkeypatch.setattr(store, "load", lambda: both)
    clear(); yield both; clear()


@pytest.fixture(autouse=True)
def fresh():
    clear(); yield; clear()


def test_default_year_is_the_current_year_when_it_is_loaded(two_years):
    assert store.default_year(date(2026, 12, 31)) == 2026
    assert store.default_year(date(2027, 1, 1)) == 2027
    assert store.default_year(date(2028, 1, 1)) == 2027


def test_helpers_take_the_year_from_the_date(two_years):
    assert pkg.is_market_open("NSE", JAN5)
    assert not pkg.is_market_open("NSE", "2027-01-04T10:00:00+05:30")
    assert pkg.is_continuous_trading("NSE", JAN5)
    assert pkg.is_market_open("NSE", "2026-12-18T10:00:00+05:30")


def test_next_trading_day_crosses_the_year_end(two_years):
    assert pkg.next_trading_day("NSE", "2027-01-01") == date(2027, 1, 1)
    assert IndiaMarketCalendar.bundled(2026).next_trading_day("2027-01-02") == date(2027, 1, 5)
    assert pkg.next_trading_day("NSE", "2027-01-02") == date(2027, 1, 5)


def test_expiry_after_the_year_end(two_years):
    assert get_expiry_day("NIFTY", "2026-12-30") == date(2027, 1, 5)


def test_constructor_and_lists_follow_the_clock(two_years, monkeypatch):
    monkeypatch.setattr(store, "default_year", lambda today=None: 2027)
    assert IndiaMarketCalendar().covers(date(2027, 6, 1))
    assert IndiaMarketCalendar.bundled().covers(date(2027, 6, 1))
    assert microstructure.settlement_holidays() == microstructure.settlement_holidays(2027)
    assert live_overrides.known_holiday_names() == live_overrides.known_holiday_names(year=2027)


def test_an_explicit_year_still_wins(two_years):
    with pytest.raises(ValueError):
        pkg.is_market_open("NSE", JAN5, year=2026)


def test_without_the_next_year_a_date_is_refused_not_guessed():
    if 2027 in store.load():
        pytest.skip("2027 data is bundled")
    for ask in (lambda: pkg.is_market_open("NSE", JAN5), lambda: pkg.next_trading_day("NSE", "2027-01-04"),
                lambda: IndiaMarketCalendar.bundled(2026).next_trading_day("2027-01-01")):
        with pytest.raises(ValueError):
            ask()
