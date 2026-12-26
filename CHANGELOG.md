# 1.8.3 (2027 data): NSE, BSE and MCX holidays and commodity sessions for 2027

- **2027 is bundled.** The data now covers 1 January 2026 to 31 December 2027 (dataset 2026.12.26.4, the same files as
  [aion-market-calendar-data](https://github.com/AION-Analytics-India/aion-market-calendar-data) commit bbc3cb4). Dates
  in 2028 are refused with `ValueError`.
- **One 2026 correction.** MCX on 15 January 2026: morning session closed, evening session open (MCX/TRD/017/2026, the
  Maharashtra municipal election). Earlier data had no MCX record for that day and answered it as a normal day. The
  agricultural evening close of 21:00 that day is noted in the record; per-contract hours are not modelled. The 16 MCX
  holiday records of 2026 now cite MCX/TRD/636/2025 instead of a page MCX has removed (source text only). A test
  compares every 2026 answer, market and sampled time with 1.8.2: only MCX on 15 January 2026 differs.
- Sources, each read from the exchange on 26 December 2026: NSE/CMTR/78111, NSE/FAOP/78112, NSE/CD/78114, NSE/DS/78120,
  NSE/COM/78146, NSE/NMFTM/78143; NSE Clearing NCL/CMPT/78124, 78129, 78132, 78136 and NCL/CD/78137; BSE notices
  20261222-8, -18, -34 and -50; MCX/TRD/719/2026. Every 2027 event names its own circular.
- Equity cash and equity derivatives, NSE and BSE: 10 weekday holidays. Currency derivatives, interest rate derivatives
  and corporate bonds: 14 (adding 19 February, 1 April, 7 April and 20 May). NSE Clearing settlement holidays are the
  same 14, so `settlement_holidays(2027)` and `is_settlement_day` answer for 2027 with no API change.
- MCX and NSE commodity derivatives: closed on 26 January, 26 March and 29 October; morning session only on 1 January;
  evening session only on 10 March, 22 March, 14, 15 and 19 April, 17 May and 16 June. The evening close is 23:55 on
  10 March (winter hours run to 12 March) and 23:30 on the others (US daylight saving from 14 March).
- **Muhurat Trading on 29 October 2027** is announced by the exchanges without timings. It is recorded as an announcement
  without a session. `muhurat_session` and `is_muhurat_trading` now raise `ValueError` for a market whose Muhurat is
  announced but not yet timed, instead of answering that there is none; NSE F&O trading-day questions for that day raise
  as before for an unknown special schedule. Regular sessions that day are closed.
- The nine 2027 holidays that fall on a weekend are listed in the data for reference only; they are not events and do
  not appear in `holidays()`.
- BSE equity now has its own 2027 records from BSE notice 20261222-8 (in 2026 BSE dates were mirrored from NSE).
- **Python 3.10 and later.** The library requires Python 3.10 or newer, with no upper limit, and is now also tested on
  Python 3.15 (CI matrix and publication gate: 3.10 to 3.15 on Linux, macOS and Windows). The optional managed software
  updater still installs only on Python 3.10 to 3.14, where its lifecycle was verified; on other versions it refuses
  before changing anything. Two updater tests used a release record that excluded 3.15 and now use the package's own
  `>=3.10`.
- Not covered: BSE currency, debt and commodity segments; NSE debt, mutual fund and SLBS segments; the 1 February 2027
  Union Budget session (not yet notified); per-contract commodity hours.
- Calendar data and Python code update separately. Installs of 1.8.2 that may refresh receive the 2027 data and the
  2026 correction at their next daily check and answer on every helper. 1.8.0 and 1.8.1 receive the data, but their
  constructor, `is_market_open` and `next_trading_day` refuse 2027 dates; releases before 1.8.0 (withdrawn) can answer
  2027 wrongly. Upgrade those, and installs that never refresh. No data refresh installs Python code.
- Tests: a 2027 check list prepared independently from the exchange notices (tests/fixtures/AION-India-2027-holiday-checks.json)
  drives new tests for every holiday, session boundary, evening close, time zone, weekend date, Muhurat, settlement,
  alias and the 2026 to 2027 transition. The year-selection rehearsal now runs on the 1.8.2 one-year dataset, kept as
  tests/fixtures/dataset_2026_12_03.

# 1.8.2 (2026-12-19): the year comes from the date asked about

**This release contains no 2027 dates.** As of 19 December 2026 NSE has not published its 2027 holidays. Dates in 2027 are
refused with `ValueError`, as before. When the official list is published and added to
[aion-market-calendar-data](https://github.com/AION-Analytics-India/aion-market-calendar-data), an installed 1.8.2 that may
refresh its data picks it up at its next daily check, without a new release and without a restart. An install that never
refreshes (`AION_IN_CALENDAR_OFFLINE=1`) needs a release that bundles the new year.

- Until 1.8.1 `is_market_open()`, `is_continuous_trading()` and `next_trading_day()` at module level, the plain constructor,
  `bundled()` without a year and `settlement_holidays()` used 2026 whatever the date, so a second year of data would not have
  reached them. They now take the year from the date asked about, or from today's date in India.
- A calendar built without naming a year answers for every loaded year, also when a new year's data arrives while the program
  is running. `bundled(2026)` stays with 2026, except that `next_trading_day` goes on into the next year when it is loaded.
- A year without data is now refused with `ValueError` everywhere, as documented. `is_trading_day`, `is_settlement_day`,
  `get_market_phase`, `muhurat_session`, `get_expiry_day` and `bundled(year)` raised `FileNotFoundError` for it. The new
  exception is both, so code that catches either one keeps working.
- `settlement_holidays()` without a year refuses when the current year is not loaded, instead of listing an earlier year.
- A caller's own calendar without events is no longer replaced by the bundled one in the settlement, phase and expiry helpers.
- No holiday, session or event changed. The bundled dataset is still 2026.12.03.1.
- The client version used for the data manifest's minimum-version check is 1.8.2, and a test keeps every stated version equal.
- The offline example and its tutorial expected the range end of 1.8.0 and failed on 1.8.1; both are corrected.
- Tests: the questions above at midnight of 1 January 2027 with and without a second year, and the real download path with an
  invented second year on a local server, including a changed file and a manifest for a newer client. The second year in the
  tests is invented and is not a statement about any exchange.

# 1.8.1 (2026-12-03): the 2026 range runs to 31 December

- The bundled dataset is now 2026.12.03.1, the same files as
  [aion-market-calendar-data](https://github.com/AION-Analytics-India/aion-market-calendar-data) commit 31a1615.
  Its 2026 range ends on 31 December instead of 25 December, so dates from 26 to 31 December 2026
  are answered instead of refused. 25 December is the only December 2026 holiday on the NSE
  holiday master (trading and clearing, all segments, checked 3 December 2026).
- Every holiday, session and event is the same as in 1.8.0, including the 8 November 2026 Muhurat
  cash and F&O sessions. No 2027 data is included; dates in 2027 are still refused.
- The client version used for the data manifest's minimum-version check is 1.8.1.
- Tests: the range end, the last week of 2026, refusals for early January 2027 and the review date
  follow the new dataset.
- Installs of 1.8.0 already receive this data at their next daily check. Upgrading matters for
  installs that never refresh (offline, or `AION_IN_CALENDAR_OFFLINE=1`).

# Data 2026.12.03 (data update, no package release)

Published in [aion-market-calendar-data](https://github.com/AION-Analytics-India/aion-market-calendar-data)
commit c7ba5ec on 3 December 2026.

- The 2026 data range ended on 25 December, the date of the last holiday record, so the calendar
  refused every question about 26 to 31 December 2026 as outside its range. The 2026 exchange
  holiday lists cover the whole year, and the NSE holiday master names no holiday after
  25 December (trading and clearing, all segments, checked 3 December 2026). The range now ends
  on 31 December 2026.
- No holiday, session or event changed. No 2027 data was added; Indian 2027 data remains unsupported.
- Installs of 1.8.0 adopt this data at their next daily check. No upgrade is needed.
- The copy bundled inside the 1.8.0 wheel still ends on 25 December. An install that never
  refreshes (offline, or `AION_IN_CALENDAR_OFFLINE=1`) keeps that range until a later release.

- Correction, same day: the first data update (commit c7ba5ec) extended the older published file
  (2026.11.03), which lacks the 8 November Muhurat cash and F&O session records shipped in 1.8.0.
  It was replaced within about three hours by commit 31a1615, which is the 1.8.0 bundle with only
  the range changed. An install that refreshed in between gets the corrected data at its next daily check.

# 1.8.0 - correctness release scope

Publication status/date: [PyPI release files](https://pypi.org/project/aion-indian-market-calendar/1.8.0/).
This source heading is not publication proof. [Dated correction and apology](docs/CORRECTNESS_ADVISORY_1_8_0.md).

- Fix unknown-date refusal, aware IST date selection, phase boundaries, notified
  NSE Muhurat behavior and loaded-reader refresh consistency. Preserve covered
  CDS INR09:00-17:00IST and currency holidays.
- Keep December7 closing-auction/derivatives rules effective-dated and preserve
  explicit contract/data-horizon limits. Indian2027data remains unsupported.
- Include complete wheel/sdist acceptance and immutable test fixtures.
- Repair concurrent refresh accounting and native NTFS/CRT lock contention,
  including Windows errno-only EACCES; retain the existing bounded timeout,
  permission refusal and no-lock-theft behavior.
- Retain the experimental managed updater; production automatic installation
  is not activated on any OS and Windows updater rollout is paused.
- Use a manual exact-artifact publication gate; no tag-triggered duplicate upload,
  no rebuild after approval, and no skip-existing concealment.
- Existing1.7.1 users need a manual environment-specific upgrade and application
  retest. Earlier affected-version ranges have not been independently established.

## Historical candidate records below

The following dated entries preserve earlier implementation/review state. Their
superseded Windows/not-tested or release-ready descriptions are not current
release authority; current scope is RELEASE_STATUS.md. History is not erased.

# Current gate notice, 14 November 2026

The Windows adapter and verification-only artifact CI are STAGED, not natively
accepted or published. Production signer/channel and actual reboot acceptance
remain blocked. See RELEASE_STATUS.md. The dated entries below are retained as
historical implementation evidence; their readiness scopes are not universal.
NSE CDS documentation now explicitly distinguishes 09:00-17:00 IST and currency
holidays from equity phases. No calendar calculation or dataset changed here.

# Staged lifecycle follow-up - UNRELEASED, 14 November 2026

- Add explicit managed setup and user-scoped macOS launchd/Linux systemd
  supervision with start/stop/status/disable/uninstall and explicit rollback.
- Preserve original pip environments; applications must select the owned runtime.
- Enforce signed rotating/revoked release identities, patch-series/Python
  compatibility, exact runtime dependency pins and explicit customer constraints.
- Defer active managed workloads and require independent admission for protected
  AION deployments. Add inherited advisory update locks and automatic recovery
  after all operation holders exit. Preserve old unknown-lock refusal.
- Exclude Windows automatic installation. Live production trust/channel and
  deployment approval remain separate gates; no universal automatic upgrade.
- Preserve all prior calendar release history, 2027 coverage limitations and
  the independent calendar correctness acceptance decision.

# Candidate remediation, 14 November 2026 (1.8.0, UNRELEASED)

- CAL-02/CAL-03: unsupported session dates refuse; aware datetime date helpers
  normalize before extracting the date. Caller records have bounded coverage.
- CAL-04/CAL-05: continuous matching follows phase boundaries; add notified NSE
  cash CAS and F&O Muhurat schedules. Retain the inclusive legacy activity
  envelope. December 7 rules remain effective-dated, with explicit expiry-
  contract limitations. CDS INR sessions and currency holidays are preserved.
- CAL-06: retire non-calendar update activation; offline also blocks RSS poll.
- CAL-07: regenerated India-only data through its manifest builder; review due
  is tied to coverage and remains visibly overdue. No 2027 data was invented.
- CAL-08/CAL-09: include complete sdist fixtures and require setuptools >=77.
- Add explicit approved-version discovery and a separate opt-in environment
  supervisor. It never installs during import/data refresh and never upgrades
  existing 1.7.1 deployments without operator adoption.
- Strengthen manifest validation, bounded HTTPS/redirect handling and atomic
  cross-process adoption. Retain validated data on rejected refreshes.

- Add separately opted-in signed-channel check/watch notices and an explicit
  automatic approved-install cycle. Optional cryptography dependency, pinned
  release authority, expiry/replay checks and allowlisted artifacts are isolated
  from normal calendar calls. Earlier users still need one manual upgrade.
- Declare and include Python 3.14 in the candidate matrix, alongside 3.10-3.13.
  Python 3.9 remains unsupported.

This entry describes staged corrections, not a PyPI or data publication. The
historical notes below are preserved verbatim.

# Changelog

## 1.8.0 (2026-11-10): refreshed data reaches every reader

Corrected Muhurat timings for 8 November 2026 (NSE circular NSE/CMTR/76941: 14:20 to 15:30)
were published in dataset 2026.11.03. An isolated refresh with 1.7.1 downloaded and verified it
correctly; the defects were in what happened afterwards.

### Fixed

- A process that had loaded data never looked again. It now re-checks the remote when the daily
  check is due and re-reads the cache when another process has refreshed it (at most every
  60 seconds, a few `stat` calls; after a failed check it waits 15 minutes before the network again).
- Calendar objects copied events and session rules when built, so an object made before a
  refresh, including the cached ones behind `is_market_open`, `next_trading_day` and the
  `microstructure` helpers, kept answering from the old data. Objects built from the store now
  rebuild themselves when the store adopts a new dataset. Objects built from a file or records
  are unchanged.
- A verified cache always won over the bundled copy, even an older cache after an upgrade. The
  newest verified dataset now wins.
- `refresh(force=True)` could adopt an older remote dataset. An older remote is now refused,
  forced or not. `force` only skips the daily throttle.
- Adoption replaced files one at a time through one shared `.staging` directory. Each refresh now
  stages privately, moves the verified set into `datasets/<version>-<hash>/` and switches the
  `ACTIVE` pointer with one atomic rename. The flat files are still written for older versions
  that share the cache. Concurrent refreshers (threads or processes) end on the same verified
  set, a slower one never switches back to an older dataset, temporary names are unique per
  call, and a reader that loses a race with cleanup falls back to the next verified dataset
  rather than to rule-only mode.
- `python -m aion_indian_market_calendar update` printed "Calendar update complete" whatever
  happened. It now exits 0 when the data is current, 1 when the refresh failed and 2 when it was
  not attempted (offline), and logs the dataset in use.
- A manifest naming a file other than `holidays_YYYY.json` is refused.
- Bundled data is dataset 2026.11.03 (copied from the data repository, hashes verified):
  NSE Muhurat 8 Nov 14:20 to 15:30 from the circular; BSE and MCX the same window from press
  reports, still marked provisional. Three Muhurat tests updated to it.

### Added

- `store.status()` also reports `directory`, `generation`, `last_check`, `check_age_hours`,
  `last_refresh` (time, result, ok; shared between processes) and `freshness`.
- `store.freshness()`: `current` (verified data, conclusively checked within 48 hours), `stale`
  or `indeterminate` (rule-only, offline, or never checked), with a reason. A caller that must not
  act on outdated sessions can refuse anything but `current`. "Current" means checked, not that the
  remote has nothing newer: a check just before a publication delays adoption until the next check
  (at most 24 hours).
- `store.refresh_succeeded(result)`, `store.generation()` and `IndiaMarketCalendar.data_generation()`.

No new network destination, no identifier, and offline mode is unchanged. Version not bumped:
the release is a separate decision.

## 1.7.2 (2026-11-02): documentation

The PyPI page now shows the 1.7 features with a working example. No code changed.

## 1.7.1 (2026-11-02): release checks repaired

Same behaviour as 1.7.0, which has a tag and never reached PyPI: its release checks failed.
Read the 1.7.0 entry below for what this release changes against 1.6.0.

- The publish workflow installed the wrong extra, so pytest was missing and no test ran.
- The no-identifier-header check matched a sentence in a docstring, now reworded. No code changed.
- Windows checkouts no longer rewrite line endings in the hash-verified data.

## 1.7.0 (2026-11-02): commodity close follows US daylight saving

### Changed

`MCX` and `NSE_COMMODITY_DERIVATIVES` now close at 23:30 IST while US daylight saving is in
effect and at 23:55 IST otherwise. The state is read from the IANA zone database for New York,
so no date is written in the package and later years need no upkeep. An explicit rule in the
data takes priority if an exchange departs from the pattern.

- MCX was wrong before this release: it stayed at 23:30 all year. From 2 November 2026 it is 23:55.
- Earlier dates are corrected too: for example 15 January 2026 and 3 March 2026 now report 23:55.
- Evening-only holiday sessions use the same close (10 and 24 November 2026 are 17:00 to 23:55),
  replacing the 1.5.0 behaviour of keeping the time in their own record.
- New: `is_us_daylight_saving(day)` and `commodity_close(day)`. `commodity_close` is the rule
  only; use `get_session` for a specific day, which also applies holidays.

The times are for non-agri contracts. MCX agri contracts close earlier (21:00 for cotton, cotton
seed wash oil and kapas, 17:00 for the others) and are not modelled per contract.

Sources: MCX/TRD/068/2026, MCX/TRD/550/2026, NSE/COM/76446, NSE/COM/71784.

## 1.6.0 (2026-10-25): settlement days, intraday phases, derivative expiries, Muhurat

### Added

New module `aion_indian_market_calendar.microstructure`, every function also exported from the
package root. No new dependency, no network access, and no change to the data or to how it is
fetched: every answer is computed from the same hash-verified data as the rest of the package, so
a holiday added through the data refresh moves settlement days and expiry dates with no release.

- `is_trading_day(day, market="NSE")`: does the market trade at all that day. Accepts a date, a
  datetime or an ISO string. Weekends count as trading days only when a special session (Muhurat)
  is scheduled.
- `is_settlement_day(day)` and `settlement_holidays(year)`: NSE Clearing's settlement days. NSE
  publishes one clearing-holiday list per segment; for 2026 the lists for CM, F&O, CD, IRD, CBM,
  COM, MF and SLBS are identical and equal, date for date, to the bundled currency-derivatives
  closures (20 dates, checked against NSE's published list on 2026-10-25). Equity therefore has
  four days that trade but do not settle: 19 February, 19 March, 1 April and 26 August 2026.
- `get_market_phase(at, market="NSE")`: one of `PRE_OPEN`, `CONTINUOUS`, `CLOSING_AUCTION`,
  `POST_CLOSE`, `MUHURAT_TRADING`, `CLOSED`, from the bundled `market_timings` and session rules
  (pre-open 09:00 to 09:15 from 7 September 2026; closing auction and post-close as already
  modelled; MCX's 08:45 to 08:59 order-cancellation window reported as `PRE_OPEN`). Windows are
  half-open. Segments with no published pre-open or post-close go straight from `CLOSED` to
  `CONTINUOUS`.
- `get_expiry_day(index_name, day, contract=None)`: the nearest expiry on or after `day`.
  NIFTY weekly on Tuesday; NIFTY, BANKNIFTY, FINNIFTY, MIDCPNIFTY and NIFTYNXT50 monthly on the last
  Tuesday (NSE circular NSE/FAOP/68747, 25 June 2025); SENSEX weekly on Thursday and monthly on the
  last Thursday (BSE notice 20250623-59, 23 June 2025). Both apply to contracts expiring from
  1 September 2025. A scheduled expiry on a trading holiday moves to the previous trading day, as
  both exchanges' illustrations show. BANKNIFTY has no weekly contract. BANKEX and SENSEX50 are not
  supported yet.
- `is_muhurat_trading(day, market="NSE")` and `muhurat_session(day, market)`: the Diwali session,
  with a `provisional` flag while the exchange has not notified the timings (true for 8 November
  2026 at the time of writing).

### Refuses rather than guesses

Settlement and expiry questions raise `ValueError` for a date outside the bundled data range
(currently 1 January to 25 December 2026), because without holiday records the answer is unknown,
not "a weekday". Expiry questions before 1 September 2025 and unknown indices raise too.

### Changed: naive datetimes warn

A naive datetime, or a time string without an offset, has always been read as IST. For a
caller elsewhere passing their own local time that gives a wrong answer with no sign of it
(00:30 in New York is 10:00 IST, an open market; a naive 00:30 reads as closed). The reading
is unchanged, so no existing caller breaks, but it now raises
`UserWarning("Naive datetime detected. Assuming IST. Pass a timezone-aware datetime to avoid
incorrect phase calculation.")`. A `date`, or a date-only string, carries no clock time and
does not warn. Silence it by passing aware datetimes, or with the standard `warnings` filters.

### Fixed

- CLI `update`: it required `--refresh-url` and defaulted to a live-events endpoint that
  `IndiaMarketCalendar.refresh` has ignored since 1.4.1, so the URL did nothing and leaving it out
  was an error. It now runs the hash-verified refresh. `--refresh-url` is still accepted, with a
  warning, so existing scripts keep working; set `AION_IN_CALENDAR_URL` to change the data source.
- README: no longer starts with Hugging Face front matter and a line saying it is a Hugging Face
  page, which is how it showed on PyPI. It now lists where the package is published.

### CI

- The test matrix starts at Python 3.10, the minimum `pyproject.toml` declares. It tested 3.9,
  where pip refuses to install the package.

## 1.5.1 (2026-10-18): package metadata correction

1.5.0 was built from a working copy that predated the 1.4.2 metadata update, so its
PyPI page showed the old description and links (an old website domain and a GitLab
source). 1.5.1 restores the 1.4.2 description and links: homepage
aionanalytics.in, source, issues and changelog on GitHub. The calendar code and data
are identical to 1.5.0.

## 1.5.0 (2026-10-18): Closing Auction Session revision, from 7 December 2026

### Changed: CAS timings from 2026-12-07

SEBI circular HO/47/11/11(3)2025-MRD-POD2/I/23843/2026 dated 15 October 2026
("Review of certain aspects of the Closing Auction Session, market timings and
settlement methodology for derivatives contracts") modifies the January 2026 CAS
framework. NSE forwarded it on 16 October 2026 (NSE/CMTR/76963). From
**7 December 2026**:

| Segment | Until 2026-12-06 | From 2026-12-07 |
|---|---|---|
| `NSE_EQUITY_FNO_UNDERLYING`, `BSE_EQUITY_FNO_UNDERLYING` continuous trading | to 15:15 | to **15:30** |
| Closing Auction Session (same segments) | 15:15 to 15:35 (20 min) | **15:30 to 15:40** (10 min) |
| `NSE_EQUITY_DERIVATIVES`, `BSE_EQUITY_DERIVATIVES` | to 15:40 | to **15:45** |
| Cash post-close session | 15:50 to 16:00 | 15:50 to 16:00 (unchanged) |
| `NSE_EQUITY`, `BSE_EQUITY` (no derivative contracts) | to 15:30 | to 15:30 (unchanged) |

The new CAS phases (para 4.2.1): reference price and transition 15:30, order entry
for limit and market orders 15:31, limit orders only 15:36, with order entry closing
at random between 15:38 and 15:40 (para 4.2.2). The reference price becomes the VWAP
of the last 15 minutes of continuous trading (para 4.3.1). All of it is in
`market_timings` under `revised_from_2026_12_07`.

On an expiry day, trading in the **expiring index derivatives contracts** stops at
15:30 (para 4.2.4). The segment itself stays open to 15:45 for other contracts and
for stock derivatives, expiring ones included (para 4.2.5), so the calendar reports
the segment as open to 15:45. The contract-level stop is in `market_timings`; the
calendar does not know which contracts expire on a given day.

Queries dated before 2026-12-07 return the August regime, so backtests stay correct.
The carry-forward of unexecuted limit and iceberg orders into CAS (para 4.8, from
8 February 2027) changes no session time and is documented only.

### Changed: the data file carries the session rules

`holidays_2026.json` now includes `session_rules`. Installs of 1.4.x read rules from
the verified data refresh, so they receive the 7 December change without upgrading.
Upgrading is still recommended: 1.5.0 has the rules built in, which matters offline
(`AION_IN_CALENDAR_OFFLINE=1`) or when the refresh cannot reach the data repository.

### Added: NSE commodity winter hours

NSE/COM/76446 dated 21 September 2026: internationally reference-able non-agri
commodities trade 09:00 to 23:55 from 2 November 2026 to 12 March 2027.
`NSE_COMMODITY_DERIVATIVES` sessions now run to 23:55 in that window. Agri contracts
keep their earlier close inside the segment. Evening-only holiday sessions keep the
times in their own records. MCX is unchanged: no MCX circular for the winter switch
had been published on 2026-10-18.

### Documented, no session change

- From 7 September 2026 the CAS-aligned futures price band also covers index futures
  (NSE/CMTR/76170, 3 September 2026).
- From 7 September 2026 the SEBI norms for ETF base price, price bands, pre-open call
  auction and close-out apply (circular of 15 June 2026; start moved from
  1 September by the circular of 28 August 2026).
- 26 August 2026 (Id-E-Milad) was a clearing holiday: equity trading open; currency,
  interest rate derivatives and corporate bonds closed. The bundled data already
  had this right; the source is now recorded.
- Muhurat Trading on Sunday 8 November 2026 is confirmed, but its timings are still
  not notified (NSE/FAOP/71777 says they "shall be notified subsequently"). The
  bundled 18:15 to 19:15 stays marked provisional.

### Fixed

- The rule-only warning no longer mentions "computed Lithuanian public holidays",
  text carried over from the sibling package.

### Not covered yet

- 2027 holidays: the exchanges have not published the 2027 lists. Bundled data still
  ends on 2026-12-25.

## 1.4.2 — documentation correction

### Fixed — calendar instance signature examples

The calendar-object method is documented consistently as
`calendar.is_market_open(at, market=market)`. The module-level convenience
helper remains market-first as `is_market_open(market, at=at)`. The distinction
is now stated in the source docstrings, README and published user guide so
copying an example cannot pass the market name where a datetime is expected.

## 1.4.1 — unreleased

### Removed — the legacy live-events refresh

`refresh_url` and the machinery behind it are gone. That path fetched from
whatever URL it was given, merged the result straight into live answers, and
cached it to `~/.aion_indian_market/live_cache.json` — **with no integrity check
of any kind**. Its default endpoint had returned 404 since before 1.4.0, so in
practice it logged an error and did nothing, which is why it survived this long
unnoticed.

In 1.4.0 that was cosmetic: it could not reach or corrupt the hash-verified
holiday data, which lives in a different directory entirely, so the only symptom
was a confusing `HTTP Error 404` in the logs when a caller passed the old URL.
It is removed anyway. A code path that accepts unverified remote data into live
answers is not worth the compatibility it buys, least of all in a package whose
point since 1.4.0 is that data is verified before it is trusted.

`refresh()` remains and is documented; it now refreshes the hash-verified dataset
and returns whether anything changed. `refresh_url` is still accepted as a
constructor argument and ignored. Use `AION_IN_CALENDAR_URL` to point the data
source elsewhere.

Four tests covering the removed path are deleted with it, with a note in
`tests/test_calendar.py` recording what they covered and why.

### Security — the taxonomy fetch now requires a hash

Found while auditing the removal above. The taxonomy manifesto path checked a
file's SHA-256 **only if the manifest supplied one**: `if expected_hash and ...`.
Omit the field and verification was skipped entirely. The thing being verified
decided whether to be verified — and that is precisely the route the 2026-06-26
incident took, a manifest with no `sha256` writing a 105-byte delta over a larger
data file. The structural guard added at the time covered a single filename; any
other `.yaml` without a hash was written unverified.

A missing hash is now a refusal. Writes are also deferred until every file in
the batch verifies, so a failure on the third no longer leaves the first two on
disk.

**Not believed exploited, and not reachable by default.** It required a caller to
pass `taxonomy_manifesto_url`, or to have had `refresh_url` set — and removing
the legacy refresh above means nothing internal calls this path any more.
`refresh_taxonomy_manifesto()` remains public, so it is hardened rather than
deleted.

*(An earlier note in this session described this as write-then-verify. That was
wrong: the mismatch check did precede the write. The defect was that the check
was optional.)*

### Fixed

- `HTTP Error 404: Not Found` no longer appears in the logs of anyone who passed
  the old refresh URL. Listed under *Known issues* in 1.4.0.

---

## 1.4.0 — 2026-09-12

Two things in this release matter more than the features: telemetry is gone, and
the holiday data can finally update itself.

### Removed — telemetry that sent a persistent install identifier

Until this release, a live refresh against an AION-owned host sent five headers.
One of them, `X-AION-Calendar-Install`, was a UUID4 written to
`~/.aion_indian_market/telemetry.json` on first use and **reused for the life of
the machine**, across upgrades and reinstalls. Alongside it went the package
version, the Python version and the operating system.

That is a persistent pseudonymous identifier. Combined with the source IP that
any HTTP request necessarily reveals, it allowed a single installation to be
followed over time. The source called it anonymous. It was not.

**Who was affected.** Library users were not: `refresh_url` defaults to `None`,
so importing this package and calling it never sent anything. **The CLI was
different** — `python -m aion_indian_market_calendar update` defaults
`--refresh-url` to an AION host, so anyone who ran it sent the identifier.

**Whether anything was recorded, we cannot say from our side.** The endpoint
returns 404, but a 404 comes *from* a server, which means the request and its
headers arrived. Whether the edge in front of it logged them, and for how long
any such logs are kept, is not answerable from this repository. We are not going
to claim it was nothing.

**What we have done.** The telemetry is deleted, not defaulted off — a code path
that can send an identifier is a liability in a published wheel even when it
never fires. The `telemetry=` keyword is still accepted so code written against
1.3.x does not break, including anyone who passed `telemetry=False`; it now
controls nothing.

**What you can do.** If you ever ran the CLI, you may safely delete
`~/.aion_indian_market/telemetry.json`. Nothing reads it any more. We have not
deleted it for you, because a package quietly removing files from your home
directory is its own bad behaviour.

`tests/test_no_egress.py` now intercepts `socket` itself and asserts that
importing the package, constructing a calendar and answering questions open no
connection at all, and that a refresh reaches only the configured host. The
telemetry cannot come back without failing the build.

Full detail: [`docs/TELEMETRY_AUDIT.md`](docs/TELEMETRY_AUDIT.md).

### Fixed — holiday data can update again

The previous refresh pointed at `api.aiondashboard.site/v1/calendar/live`, which
returns 404, and was fed by a scheduled poller that stopped running on
**2026-07-05**. `refresh_url` also defaulted to `None`, so the mechanism was
opt-in and off. **This package's holiday data has had no path to update since
July.**

It now fetches from a published data repository, on by default, at most once a
day. A new closure reaches you without a release.

### Security — hash verification and atomic swap

On **2026-06-26** a refresh with no integrity check wrote a 105-byte delta over a
larger data file and overwrote it. The guard added at
the time checked a size floor and a few required keys, which stops that exact
payload and nothing else.

Every file is now verified against a SHA-256 listed in a signed manifest.
Downloads land in a staging directory; the swap happens only if **every** file
verifies, and it is atomic. A single mismatch means nothing is adopted. The
structural check is kept as a second line.

`tests/test_incident_20260626.py` reproduces the incident — and a correctly
shaped but altered file, which the old guard could not have caught — and asserts
both are rejected.

### Changed

- Bundled data file renamed `data/events_2026.json` → `data/holidays_2026.json`,
  matching the published repository so the bundled copy verifies against the same
  manifest. Reading it directly was never part of the public API.
- `AION_IN_CALENDAR_OFFLINE=1` disables all network access.
- `AION_IN_CALENDAR_URL` overrides the data source.
- `AION_IN_CALENDAR_CACHE` chooses where refreshed data is cached. It honours
  `XDG_CACHE_HOME`, and falls back to a temp directory if neither is writable
  rather than silently giving up on updates.
- The scheduled NSE poller is deprecated. It wrote to an endpoint that no longer
  exists; maintenance now runs through the ingestion tool in the data repository.

### Known issues (fixed in 1.4.1)

- Passing the old `refresh_url` explicitly makes the legacy path fire and log
  `HTTP Error 404: Not Found`. **Cosmetic.** That path writes to
  `~/.aion_indian_market/live_cache.json` and reads nothing from the
  hash-verified store, which lives in a separate directory, so it cannot
  override bundled data or bypass verification. Verified by inspection of both
  code paths. Removed entirely in 1.4.1.

### Unchanged

Every existing query API behaves as it did. The event payload keeps its `id`,
`policy`, `impact` and time range — those were deliberately not flattened to
match the sibling Lithuanian package, because callers act on them.

---
