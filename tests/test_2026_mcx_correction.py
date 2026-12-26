"""The 2026 correction of 1.8.3: MCX on 15 January 2026 (MCX/TRD/017/2026), and nothing else in 2026.

The 1.8.2 bundle is kept as tests/fixtures/dataset_2026_12_03. Every 2026 answer of the corrected data is compared with
it, for every market, every day and several times of day; the only allowed difference is MCX on 2026-01-15.
"""
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

import pytest

import aion_indian_market_calendar as pkg
from aion_indian_market_calendar import IndiaMarketCalendar
from aion_indian_market_calendar.calendar import CANONICAL_MARKETS

IST = timezone(timedelta(hours=5, minutes=30))
OLD = Path(__file__).parent / "fixtures" / "dataset_2026_12_03" / "holidays_2026.json"
NEW = Path(pkg.__file__).parent / "data" / "holidays_2026.json"
DAY = date(2026, 1, 15)
TIMES = (time(8, 50), time(9, 5), time(10, 0), time(15, 35), time(16, 59), time(17, 30), time(21, 30), time(23, 40),
         time(23, 56))


def at(day: date, clock: time) -> datetime:
    return datetime.combine(day, clock, tzinfo=IST)


def answer(call):
    try:
        return call()
    except ValueError as exc:  # a refusal is an answer too, and must not change either
        return ("ValueError", str(exc).split(" is ")[0][:40])


@pytest.fixture(scope="module")
def old():
    return IndiaMarketCalendar.from_json(OLD)


@pytest.fixture(scope="module")
def new():
    return IndiaMarketCalendar.from_json(NEW)


def test_mcx_on_15_january_2026_has_only_the_evening_session(new):
    assert new.is_market_open(at(DAY, time(10, 0)), market="MCX") is False
    assert new.is_market_open(at(DAY, time(16, 59)), market="MCX") is False
    assert new.is_market_open(at(DAY, time(17, 0)), market="MCX") is True
    assert new.is_market_open(at(DAY, time(23, 50)), market="MCX") is True
    assert new.is_market_open(at(DAY, time(23, 56)), market="MCX") is False
    assert new.is_trading_day(at(DAY, time(12, 0)), market="MCX") is True
    assert [(s.open, s.close) for s in new.get_session(at(DAY, time(12, 0)), market="MCX")] == [(time(17, 0), time(23, 55))]


def test_the_record_keeps_the_agricultural_exception_and_cites_the_circular(new):
    event = next(e for e in new.all_events() if e.id == "MCX_SPECIAL_20260115")
    assert "MCX/TRD/017/2026" in event.metadata["source"]
    assert "21:00" in event.metadata["agri_note"]


def test_mcx_and_nse_commodity_agree_on_15_january_2026(new):
    for clock in TIMES:
        assert new.is_market_open(at(DAY, clock), market="MCX") is new.is_market_open(at(DAY, clock),
                                                                                      market="NSE_COMMODITY_DERIVATIVES")


def test_before_the_correction_mcx_was_answered_as_a_normal_day(old):
    assert old.is_market_open(at(DAY, time(10, 0)), market="MCX") is True


def test_no_other_2026_answer_changed(old, new):
    changed = []
    day = date(2026, 1, 1)
    while day.year == 2026:
        for market in sorted(CANONICAL_MARKETS):
            calls = [("trading_day", lambda c: c.is_trading_day(at(day, time(12, 0)), market=market))]
            calls += [(f"open {t}", lambda c, t=t: c.is_market_open(at(day, t), market=market)) for t in TIMES]
            for name, call in calls:
                before, after = answer(lambda: call(old)), answer(lambda: call(new))
                if before != after:
                    changed.append((day.isoformat(), market, name, before, after))
        day += timedelta(days=1)
    assert changed, "the correction should change MCX on 2026-01-15"
    assert {(d, m) for d, m, *_ in changed} == {("2026-01-15", "MCX")}, changed[:10]


def test_2026_holiday_lists_are_unchanged(old, new):
    for market in sorted(CANONICAL_MARKETS):
        assert answer(lambda: new.holidays(market, 2026)) == answer(lambda: old.holidays(market, 2026)), market
