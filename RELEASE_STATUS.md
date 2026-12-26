# Release evidence and limits

## 1.8.3 (published 26 December 2026): 2027 data

Published to PyPI on 2026-12-26 at 06:15 UTC by twine on the founder's written instruction, from the exact artifacts of
CI verify run 51905265052 (commit 4b4a7ba, tag v1.8.3): wheel sha256 8b49dca581ed499d6776577720294d0f564ebb06b6f0489dc228eaf8ffea2cd2,
sdist sha256 1b7a03b4037db66f47a53bf2e98bbf531eb6222672b74feb563893311f36e7a6; PyPI and the GitHub release show the same
hashes. The CI run passed build and 18 artifact jobs (Linux, macOS, Windows; Python 3.10 to 3.15) and the publish
preflight run 51907553343 passed; the publish workflow itself was not used for the upload.

Provenance: 1.8.3 has no PyPI provenance attestation (PyPI shows "Loss of provenance"; 1.8.1 and 1.8.2 have
attestations from publish.yml). Verify 1.8.3 by its SHA-256 against the GitHub release v1.8.3 and CI run 51905265052.
Attestations cannot be added to a published release; the next release goes through the publish workflow, which now
sets `attestations: true` and fails if PyPI shows no provenance.

Bundled dataset 2026.12.26.2: the 2026 file of 1.8.2 unchanged, plus 2027 from the exchanges' 2027 circulars,
read directly. One behaviour change: an announced Muhurat without notified timings is refused instead of
answered as "none".

| Gate | Evidence / boundary |
| --- | --- |
| 2027 data | tests/test_2027_calendar.py, driven by an independently prepared check list (tests/fixtures/AION-India-2027-holiday-checks.json) |
| 2026 data | One correction: MCX 2026-01-15 morning closed, evening open (MCX/TRD/017/2026). tests/test_2026_mcx_correction.py compares every 2026 answer with the 1.8.2 data: only MCX on that day differs |
| Older clients | 1.4.2 to 1.8.2 adopt the new data over a loopback server; no answer of any version gets worse. 1.8.2 answers 2027 on every helper, also in a running process. 1.8.0 and 1.8.1 refuse 2027 on the constructor, is_market_open and next_trading_day. Withdrawn 1.4.2 to 1.7.1 answer some 2027 questions wrongly, with or without the new data |
| Artifacts | Wheel and sdist acceptance on three operating systems runs in the verification workflow for the exact release commit; publication needs the approval phrase in scripts/verify_publication_gate.py |
| Not covered | BSE currency, debt and commodity; NSE debt, mutual fund and SLBS; Union Budget 2027 session; 2027 Muhurat timings |
| Python versions | Library: 3.10 and later; tested locally on 3.10.19, 3.11.14, 3.12.12, 3.13.9, 3.14.7 and 3.15.3 (installed wheel, full suite); CI matrix and publication gate 3.10 to 3.15 on three operating systems |
| Managed updater | Unchanged and not production-activated; installs only on Python 3.10 to 3.14 |

## 1.8.2 (19 December 2026): year selection

No calendar data changed: the bundled dataset is 2026.12.03.1, the same files as
in 1.8.1, and no 2027 date is included. As of 19 December 2026 NSE has not
published its 2027 holidays. The change is which loaded year answers a question.

| Gate | Evidence / boundary |
| --- | --- |
| One year loaded | At midnight of 1 January 2027 India time every session, settlement, phase, Muhurat and expiry question refuses with `ValueError` (tests/test_year_selection.py, fixed clock) |
| Second year published later | An invented 2027 file, served over loopback HTTP, is hash-checked, adopted and answered from by a process that was already running; a changed file or a manifest that needs a newer client is refused (same test file) |
| Artifacts | Wheel and sdist acceptance on three operating systems runs in the verification workflow for the exact released commit |
| Managed updater | Unchanged and not production-activated. `scripts/verify_managed_lifecycle.py` still names 1.8.0 as its starting version and was not run for 1.8.2 |

The rest of this file is the 1.8.0 record.

## 1.8.0 build-time release evidence and limits

This is a correctness-only release source. This file records build-time scope,
not a live PyPI status feed. Verify actual publication, date and downloadable
hashes on https://pypi.org/project/aion-indian-market-calendar/1.8.0/ and the
corresponding GitHub release. Source availability alone is not release proof.

| Gate | Evidence / boundary |
| --- | --- |
| Calendar correctness | Prior native three-OS wheel/sdist and42-case probe passed; final source/artifact acceptance is required after these documentation/publisher changes |
| macOS/Linux updater | Actual disposable launchd/systemd lifecycle16/16 each, Python3.13, run43615709127 |
| Windows library | Native Server2022 x64 wheel/sdist, Python3.10-3.14, passed in prior run; final artifact checks retained |
| Windows updater | Actual Task Scheduler17/17 each on3.10-3.14 passed; production rollout PAUSED by owner |
| Production automatic installation | BLOCKED on allOS: no approved production trust/channel/bootstrap/workload activation |
| Real reboot / Windows11 consumer | Not verified; not required to approve the separate correctness-only release |
| Python3.9 / Indian2027data | Unsupported |
| CDS | NSE INR pairs09:00-17:00IST, currency-specific holidays, within coverage; no BSE/cross-currency/expiry claim |
| Publisher | Manual exact-source/run/hash gate; no automatic tag upload, no rebuild after approval, no skip-existing |

Prior verified run: https://github.com/AION-Analytics-India/aion-indian-market-calendar/actions/runs/43615709127
Its exact23-job evidence and historical artifact hashes remain attached to that
source, not falsely attributed to a later build. The final release manifest
records new accepted hashes after the final source is frozen. Current-code
changes since that run are public copy, packaging and publishing gates; calendar
engine/data and managed-updater behavior are unchanged except the bounded Windows
CRT sharing-denial mapping in calendar-data lock acquisition. A final native
reproduction and deterministic refusal tests are required for that correction.

The publication preflight checks actual accepted artifact identity, packaged
README/license/code/data agreement, required native jobs, current ref/source,
unused PyPI version and configured trusted-publisher exchange without uploading.
Publication additionally requires exactv1.8.0tag and explicit founder GO. PyPI
trusted publishing is distinct from a production managed-update signing root.
The PyPI environment currently has no required reviewers; owner release control
must be exercised through the exact authorized manual dispatch, not assumed.

Normal pip creates no OS job or managed environment. Original application
runtimes remain unchanged. Default enrollment is not automatic installation;
experimental signed updates need separate explicit owner-controlled adoption.
The pinned controller itself is not replaced by runtime patch promotion. No
all-future-release upgrade promise is made. No production workload is modified.
