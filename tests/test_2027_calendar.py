"""The bundled 2027 data, checked against an independent check list.

tests/fixtures/AION-India-2027-holiday-checks.json was prepared separately from the package data, from the exchanges'
2027 holiday notices of 22 and 23 December 2026. It is not the package schema: schedule A is equity cash and equity
derivatives, B is currency derivatives and debt, C is commodities (morning and evening sessions), and the weekend
dates are reference only. These tests read the expectations from that file, not from the package data.
"""
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

import aion_indian_market_calendar as pkg
from aion_indian_market_calendar import IndiaMarketCalendar, microstructure, store

FIXTURE = json.loads((Path(__file__).parent / "fixtures" / "AION-India-2027-holiday-checks.json").read_text())
A = [date.fromisoformat(d) for d in FIXTURE["schedules"]["A"]["regular_closed"]]
B = [date.fromisoformat(d) for d in FIXTURE["schedules"]["B"]["regular_closed"]]
C = [(date.fromisoformat(r["date"]), r["morning"], r["evening"]) for r in FIXTURE["schedules"]["C"]["regular_sessions_open"]]
WEEKEND = [date.fromisoformat(d) for d in FIXTURE["weekend_reference_only"]]
MUHURAT = date(2027, 10, 29)
CURRENCY_ONLY = sorted(set(B) - set(A))
EQUITY = ("NSE_EQUITY", "BSE_EQUITY", "NSE_EQUITY_DERIVATIVES", "BSE_EQUITY_DERIVATIVES")
CURRENCY_AND_DEBT = ("NSE_CURRENCY_DERIVATIVES", "NSE_INTEREST_RATE_DERIVATIVES", "NSE_CORPORATE_BONDS")
COMMODITY = ("MCX", "NSE_COMMODITY_DERIVATIVES")
IST = timezone(timedelta(hours=5, minutes=30))


def at(day: date, hh: int, mm: int = 0) -> datetime:
    return datetime(day.year, day.month, day.day, hh, mm, tzinfo=IST)


@pytest.fixture(autouse=True)
def bundled_only(monkeypatch, tmp_path):
    """The data inside the installed package only: no network, an empty cache."""
    monkeypatch.setenv("AION_IN_CALENDAR_OFFLINE", "1")
    monkeypatch.setattr(store, "CACHE_DIR", tmp_path / "cache")
    for key, value in {"loaded": False, "data": {}, "source": "none", "warned": set(), "directory": None, "manifest": {},
                       "identity": None, "signature": None, "last_sync": 0.0, "last_attempt": 0.0,
                       "last_refresh": None}.items():
        monkeypatch.setitem(store._state, key, value)
    pkg._bundled_calendar.cache_clear()
    microstructure._calendar.cache_clear()
    yield
    pkg._bundled_calendar.cache_clear()
    microstructure._calendar.cache_clear()


@pytest.fixture
def cal():
    return IndiaMarketCalendar()


def test_the_fixture_is_the_one_the_counts_describe():
    assert len(A) == 10 and len(B) == 14 and len(C) == 11 and len(WEEKEND) == 9
    assert CURRENCY_ONLY == [date(2027, 2, 19), date(2027, 4, 1), date(2027, 4, 7), date(2027, 5, 20)]
    assert sum(1 for _, m, e in C if m and not e) == 1
    assert sum(1 for _, m, e in C if e and not m) == 7
    assert sum(1 for _, m, e in C if not m and not e) == 3


def test_an_offline_install_has_both_years_from_the_bundled_data():
    data = store.load()
    assert sorted(data) == [2026, 2027]
    assert store.source() == "bundled"
    assert data[2027]["range"]["start"] == "2027-01-01" and data[2027]["range"]["end"] == "2027-12-31"


@pytest.mark.parametrize("market", EQUITY)
def test_equity_and_equity_derivatives_close_on_the_ten_weekdays(cal, market):
    assert cal.holidays(market, 2027) == A


@pytest.mark.parametrize("market", CURRENCY_AND_DEBT)
def test_currency_and_debt_close_on_the_fourteen_weekdays(cal, market):
    assert cal.holidays(market, 2027) == B


@pytest.mark.parametrize("day", A)
@pytest.mark.parametrize("market", ("NSE", "BSE", "NSE_CURRENCY_DERIVATIVES"))
def test_each_equity_holiday_is_not_a_trading_day(cal, day, market):
    assert cal.is_trading_day(at(day, 12), market=market) is False


@pytest.mark.parametrize("day", B)
def test_each_currency_holiday_is_not_a_trading_day(cal, day):
    assert pkg.is_trading_day(day, "CDS") is False


@pytest.mark.parametrize("day", CURRENCY_ONLY)
def test_the_four_currency_only_closures_leave_equity_trading(cal, day):
    assert cal.is_trading_day(at(day, 12), market="NSE_CURRENCY_DERIVATIVES") is False
    assert cal.is_trading_day(at(day, 12), market="NSE") is True
    assert cal.is_trading_day(at(day, 12), market="NFO") is True
    assert cal.is_market_open(at(day, 11), market="NSE") is True


def test_equity_cash_and_equity_derivatives_have_the_same_holidays(cal):
    assert cal.holidays("NSE_EQUITY", 2027) == cal.holidays("NSE_EQUITY_DERIVATIVES", 2027)
    assert cal.holidays("BSE_EQUITY", 2027) == cal.holidays("BSE_EQUITY_DERIVATIVES", 2027)
    assert cal.holidays("NSE_EQUITY", 2027) == cal.holidays("BSE_EQUITY", 2027)


@pytest.mark.parametrize("day, morning, evening", C)
@pytest.mark.parametrize("market", COMMODITY)
def test_each_commodity_exception_day(cal, market, day, morning, evening):
    assert cal.is_market_open(at(day, 10), market=market) is morning
    assert cal.is_market_open(at(day, 18), market=market) is evening


@pytest.mark.parametrize("market", COMMODITY)
def test_commodity_full_closures_are_holidays(cal, market):
    full = [day for day, m, e in C if not m and not e]
    assert full == [date(2027, 1, 26), date(2027, 3, 26), MUHURAT]
    assert cal.holidays(market, 2027) == full


@pytest.mark.parametrize("market", COMMODITY)
def test_the_morning_only_day_closes_at_the_session_boundary(cal, market):
    day = date(2027, 1, 1)
    assert cal.is_market_open(at(day, 9, 0), market=market) is True
    assert cal.is_market_open(at(day, 16, 59), market=market) is True
    assert cal.is_market_open(at(day, 17, 1), market=market) is False
    assert cal.is_market_open(at(day, 23, 0), market=market) is False


@pytest.mark.parametrize("market", COMMODITY)
def test_an_evening_only_day_opens_at_the_session_boundary(cal, market):
    day = date(2027, 3, 22)
    assert cal.is_market_open(at(day, 16, 59), market=market) is False
    assert cal.is_market_open(at(day, 17, 0), market=market) is True


@pytest.mark.parametrize("market", COMMODITY)
def test_evening_close_follows_us_daylight_saving(cal, market):
    # US daylight saving starts 2027-03-14: 23:55 before it, 23:30 after it.
    assert cal.is_market_open(at(date(2027, 3, 10), 23, 50), market=market) is True
    assert cal.is_market_open(at(date(2027, 3, 10), 23, 56), market=market) is False
    assert cal.is_market_open(at(date(2027, 3, 22), 23, 29), market=market) is True
    assert cal.is_market_open(at(date(2027, 3, 22), 23, 31), market=market) is False
    # A regular day in each season.
    assert cal.is_market_open(at(date(2027, 3, 11), 23, 50), market=market) is True
    assert cal.is_market_open(at(date(2027, 7, 14), 23, 50), market=market) is False
    assert cal.is_market_open(at(date(2027, 11, 10), 23, 50), market=market) is True


def test_the_evening_session_ends_before_midnight(cal):
    assert cal.is_market_open(at(date(2027, 3, 22), 23, 59), market="MCX") is False
    assert cal.is_market_open(at(date(2027, 3, 23), 0, 0), market="MCX") is False
    assert cal.is_market_open(at(date(2027, 3, 23), 10, 0), market="MCX") is True


def test_owner_representative_mcx_cases(cal):
    cases = {(date(2027, 1, 1), 10): True, (date(2027, 1, 1), 18): False,
             (date(2027, 1, 26), 10): False, (date(2027, 1, 26), 18): False,
             (date(2027, 3, 22), 10): False, (date(2027, 3, 22), 18): True,
             (date(2027, 3, 26), 10): False, (date(2027, 3, 26), 18): False}
    for (day, hour), expected in cases.items():
        assert cal.is_market_open(at(day, hour), market="MCX") is expected, (day, hour)


def test_timezone_aware_inputs_in_other_zones(cal):
    # 2027-03-22 12:30 UTC is 18:00 IST (evening open); 04:30 UTC is 10:00 IST (morning closed).
    assert cal.is_market_open(datetime(2027, 3, 22, 12, 30, tzinfo=timezone.utc), market="MCX") is True
    assert cal.is_market_open(datetime(2027, 3, 22, 4, 30, tzinfo=timezone.utc), market="MCX") is False
    # 2027-01-25 20:00 UTC is 26 January 01:30 IST: a holiday in India.
    assert cal.is_trading_day(datetime(2027, 1, 25, 20, 0, tzinfo=timezone.utc), market="NSE") is False


@pytest.mark.parametrize("day", WEEKEND)
def test_weekend_holidays_are_closed_and_not_counted_as_holidays(cal, day):
    assert day.weekday() >= 5
    assert cal.is_trading_day(at(day, 12), market="NSE") is False
    for market in EQUITY + CURRENCY_AND_DEBT + COMMODITY:
        assert day not in cal.holidays(market, 2027)


def test_weekend_holidays_are_kept_for_reference_in_the_data():
    listed = [date.fromisoformat(item["date"]) for item in store.payload_for(2027)["weekend_holidays"]]
    assert listed == WEEKEND


@pytest.mark.parametrize("market", ("NSE", "BSE", "CDS", "MCX", "NSE_COMMODITY_DERIVATIVES", "BFO"))
def test_muhurat_is_announced_without_timings_and_is_refused(market):
    with pytest.raises(ValueError, match="not notified|unknown"):
        pkg.muhurat_session(MUHURAT, market)
    with pytest.raises(ValueError, match="not notified|unknown"):
        pkg.is_muhurat_trading(MUHURAT, market)


def test_muhurat_day_regular_sessions_stay_closed(cal):
    for market in ("NSE", "BSE", "CDS", "MCX", "NSE_COMMODITY_DERIVATIVES"):
        assert cal.is_trading_day(at(MUHURAT, 12), market=market) is False
        for hour in (10, 18):
            assert cal.is_market_open(at(MUHURAT, hour), market=market) is False
    with pytest.raises(ValueError):  # F&O special-session schedule unknown, as for any untimed Muhurat
        cal.is_trading_day(at(MUHURAT, 12), market="NFO")


def test_a_segment_without_a_muhurat_announcement_has_none(cal):
    assert pkg.muhurat_session(MUHURAT, "NSE_INTEREST_RATE_DERIVATIVES") is None
    assert pkg.muhurat_session(date(2027, 10, 28), "NSE") is None


@pytest.mark.parametrize("day", [date(2027, 1, 4), date(2027, 2, 19), date(2027, 6, 15), date(2027, 12, 31)])
def test_normal_weekdays_trade(cal, day):
    for market in ("NSE", "BSE", "NFO", "MCX"):
        assert cal.is_trading_day(at(day, 12), market=market) is True
    assert cal.is_market_open(at(day, 11), market="NSE") is True


def test_the_year_end_transition(cal):
    # next_trading_day answers "on or after": a trading day returns itself.
    assert pkg.next_trading_day("NSE", "2026-12-31") == date(2026, 12, 31)
    assert pkg.next_trading_day("NSE", "2027-01-02") == date(2027, 1, 4)
    assert IndiaMarketCalendar.bundled(2026).next_trading_day("2027-01-02") == date(2027, 1, 4)
    assert pkg.next_trading_day("NSE", "2027-01-26") == date(2027, 1, 27)
    assert pkg.next_trading_day("CDS", "2027-02-19") == date(2027, 2, 22)
    assert pkg.next_trading_day("NSE", "2027-02-19") == date(2027, 2, 19)
    assert cal.is_trading_day(at(date(2026, 12, 31), 12), market="NSE") is True
    assert cal.is_trading_day(at(date(2027, 1, 1), 12), market="NSE") is True


def test_settlement_holidays_follow_nse_clearing(cal):
    assert pkg.settlement_holidays(2027) == B
    assert pkg.is_settlement_day(date(2027, 4, 1)) is False
    assert pkg.is_trading_day(date(2027, 4, 1), "NSE") is True
    assert pkg.is_settlement_day(date(2027, 4, 2)) is True


@pytest.mark.parametrize("alias, segment", [("NSE", "NSE_EQUITY"), ("NFO", "NSE_EQUITY_DERIVATIVES"), ("BSE", "BSE_EQUITY"),
                                            ("BFO", "BSE_EQUITY_DERIVATIVES"), ("CDS", "NSE_CURRENCY_DERIVATIVES"),
                                            ("IRD", "NSE_INTEREST_RATE_DERIVATIVES"), ("CBRICS", "NSE_CORPORATE_BONDS"),
                                            ("MCX-COMMODITIES", "MCX")])
def test_aliases_answer_like_their_segment(cal, alias, segment):
    assert cal.holidays(alias, 2027) == cal.holidays(segment, 2027)


def test_2026_answers_are_unchanged(cal):
    assert cal.holidays("NSE_EQUITY", 2026)[:3] == [date(2026, 1, 15), date(2026, 1, 26), date(2026, 3, 3)]
    assert len(cal.holidays("NSE_EQUITY", 2026)) == 16
    assert cal.is_trading_day(at(date(2026, 12, 28), 12), market="NSE") is True


def test_a_year_after_2027_is_refused_not_answered_from_2027():
    with pytest.raises(ValueError):
        pkg.is_trading_day(date(2028, 1, 4), "NSE")
    with pytest.raises(ValueError):
        IndiaMarketCalendar().is_trading_day(at(date(2028, 1, 4), 12), market="NSE")


def test_an_unavailable_remote_keeps_the_bundled_2027(monkeypatch):
    monkeypatch.delenv("AION_IN_CALENDAR_OFFLINE")
    monkeypatch.setattr(store, "REMOTE_BASE", "http://127.0.0.1:9")  # nothing listens; refused at once
    result = store.refresh(force=True)
    assert not store.refresh_succeeded(result)
    assert sorted(store.load(auto_refresh=False)) == [2026, 2027]
    assert pkg.is_trading_day(date(2027, 2, 19), "CDS") is False
