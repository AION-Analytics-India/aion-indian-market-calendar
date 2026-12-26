# Development journal

## 2026-11-14 - isolated 1.8.0 repair candidate

Founder scope: repair audited defects, add explicit software discovery and
managed upgrades, prove artifact installations. No publication/deployment.
Base fbe7c310ec0d953350dc53465ceb3360e1f8198d. The original checkout's
unrelated AGENTS.md edit was preserved. Public README additions at pinned
5e7d189c were reconciled in this candidate only; no remote was written.

Mapping impact: CAL-API/ENGINE/PHASE/STORE/DATA/CLI, new CAL-DISCOVERY and
CAL-UPDATER boundaries. SITE_MAP and its diagram were updated. Date refusal
and continuous matching are intentional correctness changes, not cosmetic.
The old warning-only test was strengthened to require refusal. Lifecycle
assertions remain intact and use an exact historical November 3 fixture.
Full results and artifact identities are retained in the release handoff.

Final review strengthened unknown NSE F&O schedule refusal across both class
and convenience APIs and removed another product's cache-path resolution from
retired compatibility validation. Source tests and final artifact tests cover
these boundaries. Original fixture snapshots and published 1.7.1 remain intact.

Clarified existing-client notifications: earlier releases cannot gain a checker
retroactively. Added a separately opted-in signed-channel check/watch cycle,
notification-only default and explicit approved-install mode. Production trust
keys/channel hosting/service activation remain unconfigured. Local ephemeral
keys exercise the actual cryptographic verification and download-to-promotion
path. This changes the candidate dependency/test inventory, not any deployment.


## 2026-11-14 - final auto-update verification wording

Staged README clarification after a fresh artifact-level bootstrap and real
60-second timer test. Ordinary pip installation does not register a service,
adopt a managed environment or enable later patches. Key/channel activation,
persistent scheduling and lifecycle controls remain production blockers.
NO_MAP_IMPACT to implementation; no runtime file or audited artifact changed.


## 2026-11-14T13:48:34.545348+00:00 | Managed update lifecycle candidate

Implemented explicit managed setup, immutable controller/runtime separation, per-user launchd/systemd operations, actual status readback, compatible patch-series and exact dependency constraints, root-signed rotating/revoked release identities, workload leases and protected controller admission. Real macOS job completed unattended signed update and automatic interrupted-operation recovery. Native Linux testing exposed repeated-disable/uninstall behavior for external links; repaired using inactive/disabled provider readback. The final candidate is being retested; production trust remains independently blocked. No public release or production changes.


## 2026-11-14T14:02:22.419498+00:00 | Final lifecycle evidence and offline publisher boundary

Final runtime wheel passed 15 native lifecycle cases each on macOS launchd and Linux systemd, including unattended patch execution, actual kill/recovery, rotation/revocation, rollback, disable/uninstall and no remaining jobs. Installed wheel and sdist suites passed 274 cases each; Linux Python3.11/3.12 suites passed 274 each; independent calendar probe passed42/42. Linux3.12 host lacks ensurepip, so managed setup safely refuses before root creation. Added separately tested offline signing CLI; production trust/channel remains unverified. No production service, repository publication or workload change.


## 2026-11-14T15:13:47.699043+00:00 | Three-platform review candidate

Added staged native Windows Task Scheduler/WinAPI adapters to the existing managed lifecycle, with no alternate signing or promotion implementation. Added native artifact CI and portable lifecycle driver with in-memory Windows TLS fixtures. Focused macOS changed-code tests passed 68 with no skips. Native CI is explicitly owner-authorized but pending execution. Current docs now use RELEASE_STATUS.md, preserve historical results and show separate calendar/updater/Windows 11/trust gates. CDS documentation explicitly covers NSE INR pairs 09:00-17:00 IST and currency holidays. Mapped CAL-WINDOWS-ADAPTER, CAL-CI-ARTIFACTS, CAL-OS-LIFECYCLE and test TLS boundaries. No calendar calculations/data, production or public default branch changed.


## 2026-11-14T15:23:13.451890+00:00 | Native CI corrections

Native verification branch was explicitly authorized and submitted. First CI source tree matched local source byte-for-byte. Linux actual scheduled lifecycle passed. Native artifact tests exposed a real concurrent-refresh outcome race plus Windows adapter/fixture defects. Retained every failure and unchanged acceptance assertion. Reconcile adoption timeout only by verified equal/newer data, fix native child capture semantics, bound PowerShell JSON to one line and supply required Windows OS profile variables. Add real native locked-pointer and process-tree tests. Replace retired macos-14 label with officially supported macos-15.


## 2026-11-14T15:31:39.216747+00:00 | Native acceptance round three

Native second run exposed a pre-existing older-manifest freshness-marker mutation, which is now repaired without changing the regression. Native Windows lease/tree tests executed; corrected pointer fixture to read only after releasing its intentionally exclusive handle. ACL enumeration now requests SID identities directly rather than doing account-name resolution. Replace Windows SslStream test TLS after native handshake failure with in-memory OpenSSL. Added Windows-only test dependency compatible with the existing cryptography range; normal library/updater dependencies unchanged. Local trusted/untrusted TLS smoke and fixture teardown passed.


## 2026-11-14T15:38:16.653807+00:00 | Scheduler acceptance closure

Third native run passed the non-Windows package gates and native Windows lease/process-tree checks, but ACL helper console input still timed out. Replaced redirected Console.In with encoded non-secret path/task metadata, with an explicit allowed-field set; credentials/private keys are never accepted. Mac scheduled update had started before the 110-second test cutoff without a terminal failure. Set the observation window to 330 seconds (poll interval plus bounded worker envelope), retaining exact state/signature/rollback assertions and recording elapsed time. This is test observation, not an SLA. Restrict uploaded lifecycle evidence to JSON/log receipts, not thousands of environment files.


## 2026-11-14T15:43:41.301220+00:00 | Native module boundary

Native Windows startup works in the full runner environment but stalls in stripped child environments. The next candidate pins module loading to the system PowerShell Utility module and uses direct .NET process/ACL APIs instead of autoloaded management/security cmdlets. This is a narrowly scoped native-boundary correction; it is not yet a proven native fix. Portable adapter/verifier tests remain 11/11. No permission or trust checks removed.


## 2026-11-14T15:49:14.598288+00:00 | Terminal receipt and native diagnostics

Native Windows package artifacts now pass Python 3.10-3.14, including independent probes and kernel primitives. The real scheduler still fails during registration, so added only phase/HRESULT diagnostic codes (no identity, path, credential or exception text) to distinguish policy denial from contract defects. Mac evidence proves signed 1.8.1 installation; immediate run correctly encountered the still-held safety lease. The harness now waits for the upgraded supervisor receipt emitted after lease release, not CURRENT.json alone. No workload guard was weakened.


## 2026-11-14T15:53:59.157672+00:00 | Native task XML gate

Native registration diagnostic confirmed SCHED_E_MALFORMEDXML (0x8004131A), not a request for broader permissions. Omit the byte-encoding declaration from Unicode COM task XML and require TASK_VALIDATE_ONLY before create-only registration. Keep InteractiveToken, least privilege, no passwords and ownership checks. Extend actual Windows scheduler lifecycle matrix to Python 3.10-3.14; macOS/Linux native lifecycle remains separately tested. No release activation.


## 2026-11-14T16:05:58.344917+00:00 | Provider identity and NTFS contention

Native task XML now validates and registers, but the provider returns principal names as well as SIDs. Ownership verification resolves the provider principal to its actual SID and compares with the current authorized SID; no short-name trust or permission expansion. Added per-invariant failure phases. A native Windows Python3.10 data-refresh contention failure returned access-denied for a transient NTFS delete-pending lock. Existing five-second bounds now retry only documented sharing/delete-pending native error codes while never stealing a stale lock; original concurrent assertions remain unchanged.


## 2026-11-14T16:15:07.586953+00:00 | Durable enrollment ownership

Persist Windows task registration intent before provider mutation so a killed setup retains an exact owned task record. Treat only SCHED_E_TASK_NOT_RUNNING as idempotent stop and still require provider readback. Matching setup contracts return actual status without mutation or automatic re-enablement; changed/legacy contracts refuse. Native driver now kills a setup after real disabled-task creation and verifies two uninstalls. Documentation clarifies local notices, pinned controller ownership and managed offline runtime; no universal auto-upgrade claim.


## 2026-11-14T16:23:49.108845+00:00 | Native fixture closure

Current native artifact jobs pass all 15 OS/Python combinations. Windows real scheduled patch, rejection, recovery, rollback, revocation and teardown core cases pass. Remaining failures identified in the fixtures: Python3.10 controller closure omitted typing_extensions required by its cryptography version, and partial-setup callback read a mutated argv instead of a captured marker path. Added the missing target dependency and captured marker before argv mutation. Health/pip-check and crash assertions remain intact. Native finalization continues.


## 2026-11-14T16:34:33.180769+00:00 | Native readback and release limits

Native GitHub artifact matrix passes all 15 OS/Python combinations. Actual Windows Task Scheduler lifecycle passes17 cases on Python3.10-3.14; Linux passes16. Final native Mac rerun is tracked separately from the already successful same-runtime run. Updated current README, release state and contract to reflect executed evidence without claiming production readiness. No runtime/source dependency changed in this documentation-only commit. No additional CI rerun is needed to test prose.


## 2026-11-14T16:35:41.515354+00:00 | Final native provider readback

Read back all15 package artifacts and7 native lifecycle artifacts. All23 GitHub jobs passed;17 lifecycle cases per Windows3.10-3.14 and16 per Mac/Linux3.13. Verified exact wheel/sdist bytes against provider inventory. Current change records results only; no runtime edits, synthetic patch publication or production change.


## 2026-11-14T17:01:49.256271+00:00 | Final correctness release preparation

Prepared correctness-only1.8.0 public README/advisory/CHANGELOG and preserved older candidate history. Removed unsupported competitor-failure keywords. Replaced duplicate-prone automatic tag publisher with manual exact-artifact preflight/publish gates. Final artifacts will be rebuilt after copy/package changes, all15 native package combinations retained, optional managed lifecycle not repeated because implementation unchanged. Added real trusted-publisher OIDC preflight that mints/discards a short-lived credential without upload. Owner GO remains mandatory.


## 2026-11-14T17:10:35.695301+00:00 | Final source consistency

Final scan found obsolete tag-triggered release guidance and local-only tutorial text after initial freeze. Corrected them before owner GO and required a fresh source/artifact acceptance. Runtime package code/data and optional updater behavior unchanged; no release mutation.


## 2026-11-14T17:16:21.618106+00:00 | Windows CRT boundary closure

Final native run43619699929 found an actual Windows3.13 concurrent refresh failure: verified adoption by one peer, another os.open reports errno13 without winerror. CPython calls CRT _wopen and reports errno; Microsoft documents sharing errors under EACCES. Added Windows-only bounded handling, preserving POSIX refusal and five-second timeout. Source/package artifacts must be rebuilt again; earlier candidates remain superseded evidence. No production change.


## 2026-11-16 - public documentation closure

Verified the published 1.8.0 registry record and current canonical README. Corrected stale release/coverage wording in SITE_MAP.md and added docs/PUBLICATION_STATUS_20261116.md. Preserved original candidate journals and immutable release artifacts. Provider readback and remaining description-metadata limits are documented separately from code validation. NO_MAP_IMPACT runtime: no code, data, updater activation or deployment topology changed; documentation ownership and proof are mapped.


## 2026-12-06 - remove another product's internal file details from comments and messages

Owner-authorized public-surface remediation ("make sure no methodologies of any repo is exposed"). Comments, docstrings, error-message text, the docs/TELEMETRY_AUDIT.md note, two CHANGELOG sentences and the free-text `note` field of the bundled and fixture manifests no longer describe another AION product's data file (its size, name in prose, or role). Functional code is unchanged: the legacy filename literal and the required-key tuple used by the retired guard remain, because changing them would change behavior and needs a release decision. Tests: 323 passed offline (scratch venv with `.[test,updates]`). No PyPI release; the 1.8.1 wheel keeps the old text until the next release (owner decision). NO_MAP_IMPACT: no file added, removed or renamed; no dependency, data or runtime behavior changed.


## 2026-12-06 - README leads with install, quick start and scope against general calendars

Owner request to fix developer discovery. The README opened with release notes, a correction notice and updater internals; a visitor saw no usage until line 113. It now opens with a one-line install, a quick start whose seven results were produced by release 1.8.1 offline, and a table of what this package covers that pandas_market_calendars 5.7.0 and exchange_calendars 4.13.4 do not (MCX, currency derivatives, the 8 November 2026 Sunday Muhurat session, settlement holidays, expiry days, intraday phases). Each row was checked on 6 December 2026 against the installed packages and their source, including pandas_market_calendars' own note that weekend Muhurat sessions cannot be represented. The release notes, the 14 November correction and the upgrade advice are unchanged in wording and moved under "Release notes, corrections and upgrade advice"; a script checked that every original line is still present. The PyPI page keeps the 1.8.1 README until the next release. NO_MAP_IMPACT: README and this journal only; no code, data, file layout or dependency changed.


## 2026-12-19 - release 1.8.2 prepared: year selection

The year selection change was reviewed against a fixed clock at midnight of 1 January 2027. Found and corrected: the settlement, phase, Muhurat and expiry helpers raised FileNotFoundError, not the documented ValueError, for a year without data; a plain calendar object in a running program stayed with the year it was built in, and one built after New Year would have refused the old year; settlement_holidays() without a year would have listed the earlier year; a caller's empty calendar was replaced by the bundled one; the offline example still expected the 1.8.0 range end. The real refresh path was run over loopback HTTP with an invented second year, hash checks included. No 2027 date is bundled: NSE had not published its list on 19 December 2026. Not changed: events_on(), between() and upcoming() list the recorded events and return nothing for an unloaded year, they do not refuse. Open before 2027 data is published: confirm that NSE Clearing's 2027 holidays equal the currency derivatives closures, because the settlement answer relies on that equality, which was checked for 2026 only.


## 2026-12-26 - release 1.8.3 prepared: 2027 data

Owner request: reconcile the 2027 data against every 2027 exchange circular and an independent check list, then
prepare a release that bundles it. Sixteen documents were read from the exchanges (NSE, NSE Clearing, BSE, MCX). The
data commit, the check list and the circulars agree on every market and date; the reconciliation added BSE's own
records, per-event circular citations, a Muhurat announcement without a session, weekend reference dates and a source
register. Code change: muhurat_session refuses an announced Muhurat that has no notified timings. The year-selection
rehearsal runs on the 1.8.2 one-year dataset, as its own docstring foresaw. A settlement proposal is in
docs/proposals/settlement-calendar.md. AGENTS.md gains yearly checks, including the 1 February Union Budget session
(check in the second week of January). SITE_MAP.md is updated.

## 2026-12-26 - release 1.8.3 candidate corrected after the owner's conditional GO

The owner authorised a narrow exception to the 2026 freeze: MCX on 15 January 2026 (MCX/TRD/017/2026) is corrected
in the data and bundled; a sweep over every 2026 day, market and sampled time shows no other answer changed. The
MCX/TRD/636/2025 source correction is included. A compatibility matrix by version and API path replaced the earlier
one-path claim (journal of mistakes). README states the separation of automatic data refresh and owner-controlled
software upgrades.

## 2026-12-26 - Python 3.10 and later

Owner: "make it compatible for python 3.10 and above". The library already declared >=3.10 with no upper limit; it was
tested only to 3.14. On 3.15.3 the installed wheel passed 534 of 537 tests; the three failures were updater tests whose
synthetic release record declared <3.15 and one test that met the updater's 3.10-3.14 gate before its own check. The
fixture now declares >=3.10, that test skips outside the gate, and a new test pins the gate. CI and the publication gate
now require 3.10 to 3.15 on all three operating systems. The managed updater's own range is unchanged.

## 2026-12-26 - release 1.8.3 published

CI verify run 51905265052 passed (after a probe fix, a skip fix and a re-run of three macOS jobs cancelled for runner
capacity); the publish preflight passed. On the founder's written instruction the exact CI artifacts were uploaded with
twine; PyPI and the GitHub release v1.8.3 show the CI hashes, and a clean install from PyPI answers the 2027 checks
offline. AGENTS.md records the exception.
