# Proposal: per-segment settlement calendar

Status: proposal, not implemented. Written 26 December 2026 with release 1.8.3. Nothing here is a claim
about current behaviour.

## What exists today

- `settlement_holidays(year)` and `is_settlement_day(day)` answer from one list: the currency derivatives
  holidays of the year, used as NSE Clearing's settlement list.
- For 2027 that is correct for the capital market, F&O and currency segments: NSE Clearing's circulars
  NCL/CMPT/78129, NCL/CMPT/78136 and NCL/CD/78137 (22 December 2026) list the same 14 weekdays.

## What is missing

1. **Per-segment settlement lists.** NSE Clearing publishes separate lists for CM, F&O, currency and SLBS
   (2027: NCL/CMPT/78132 for SLBS settlement, NCL/CMPT/78124 for SLBS transactions). They agree in 2027 except
   SLBS transactions (10 dates, the equity list), but nothing guarantees they always will.
2. **`next_settlement_day(day, segment=...)`**, the next day on or after *day* on which the segment settles.
3. **BSE and MCX clearing calendars** (Indian Clearing Corporation, MCXCCL) are not represented.

## Proposed shape

- Data: settlement holidays as their own events per segment (for example `NCL_CM_SETTLEMENT_HOLIDAY_YYYYMMDD`
  with category `SETTLEMENT_HOLIDAY`), each citing its circular, kept apart from trading holidays.
- API, additive only: `settlement_holidays(year, segment="NSE_CM")`, `is_settlement_day(day, segment="NSE_CM")`
  and `next_settlement_day(day, segment="NSE_CM")`. Without `segment` the current behaviour stays.
- A segment without its own list refuses with `ValueError`; it never falls back to a trading list.
- Settlement is never inferred from trading. Unsupported segments are listed in the README.

## Before implementing

- Decide whether older clients may receive settlement events in the shared data (they would read them as
  unknown categories; test 1.5.1 to 1.8.3 against such a file first).
- Agree the segment names with the existing market aliases.
