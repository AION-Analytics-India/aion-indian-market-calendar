Current release authority: [RELEASE_STATUS.md](RELEASE_STATUS.md). Read before claiming a platform, updater or release gate passed.

# AGENTS.md - aion-indian-market-calendar

Rules for any automated agent, and any contributor, working in this repository. This is a
public repository: everything here is published.

This is **aion-indian-market-calendar**, an MIT-licensed Python package for Indian market
trading days, settlement days, intraday phases, derivative expiries and holidays (NSE, BSE, MCX,
currency derivatives). It is maintained by AION Analytics.

- **Source of truth for structure and dependencies: [`SITE_MAP.md`](SITE_MAP.md).** Read it before
  adding anything.
- Release notes: [`CHANGELOG.md`](CHANGELOG.md). User documentation: [`README.md`](README.md).

## Repository Hygiene & Site Maps

1. **The Site Map is Law:** Every product repository must maintain a `SITE_MAP.md` at its root. Before creating a new script, folder, or dependency, you must check the `SITE_MAP.md` to ensure you are not duplicating existing logic or breaking architectural boundaries.
2. **Update on Change:** Any time you add a new script, modify a core dependency, or deprecate a file, you must update the `SITE_MAP.md` in the same commit/session.
3. **No Scattered Debris:** Never create ad-hoc scripts in the root directory. All new scripts must go into the appropriate `scripts/` or `src/` subdirectory.
4. **Cross-Repo Reading:** You may only read files from another AION repo if the dependency is explicitly documented in your repo's `SITE_MAP.md`.
5. **SITE_MAP Synchronization:** Every commit (in a repository without git, every change session) that adds, removes, renames, or changes the dependency of a file/folder MUST include an update to the repository's `SITE_MAP.md`. No code change is complete without a map update. (Added 2026-10-27, owner instruction.)

## Rules specific to this package

- **Facts come from primary sources.** Holidays, session timings and expiry rules are taken from
  the exchange (NSE, BSE, MCX) or the regulator (SEBI, RBI), never from a blog or a broker page,
  and the circular or notice is cited where the rule is written.
- **Refuse rather than guess.** Where the data has no answer (a date outside the bundled range, an
  index without a sourced expiry rule), raise. Never fall back to a weekday guess silently.
- **Data does not change here.** The published data, and the tool that edits it, live in
  [aion-market-calendar-data](https://github.com/AION-Analytics-India/aion-market-calendar-data).
  The bundled copy in `src/aion_indian_market_calendar/data/` is the offline fallback. Never edit a
  `manifest.json` by hand, and never put a test date into published data.
- **No network in offline mode; no persistent installation identifier.** Online
  data loads can check approved public data under the bounded refresh policy.
  Software checks require separate opt-in. Historical phrasing follows only as
  context; the current contract is docs/UPDATE_CONTRACT.md.
- **Offline regression gates.** `tests/test_no_egress.py`
  and `tests/test_no_telemetry.py` guard this and must stay green.
- **Information, not advice.** The package reports when markets trade and settle. Nothing in the
  code or the documentation tells anyone what to trade.
- **Releases** go only through the manual exact-artifact workflow in
  `.github/workflows/publish.yml`, after explicit founder GO. Its preflight mode
  verifies the existing PyPI publisher without uploading. Publish mode requires
  the exact approved source/run/hashes and that version's tag; a tag alone uploads nothing.
  Never rebuild after artifact approval, upload from a laptop, force-push or
  rewrite published history.
  Dated note, 25 October 2026: the founder granted a one-time exception to this rule for release
  1.6.0, which was uploaded to PyPI from a maintainer's machine with twine, because the publish
  workflow has never run in this repository. The rule stands for later releases.
  Dated note, 2 November 2026: on the founder's written instruction, release 1.7.1 was uploaded to PyPI
  with twine from a maintainer's machine, after a byte comparison of the wheel against the tag. The tag
  workflow ran at the same time, passed its checks and stopped at the upload with "File already exists".
  The rule stands for later releases.
  Dated note, 26 December 2026: on the founder's written instruction ("use the pypi tokens from tokens file and push
  the new wheel"), release 1.8.3 was uploaded to PyPI with twine from a maintainer's machine. The uploaded files are
  the exact CI-built artifacts of verify run 51905265052 (commit 4b4a7ba, tag v1.8.3), byte-checked against their
  SHA-256 before upload; nothing was rebuilt. The publish preflight (run 51907553343) had passed. PyPI shows the same
  hashes. The rule stands for later releases.
- **Provenance.** Only the publish workflow (Trusted Publishing) gives PyPI provenance (PEP 740 attestations); an
  upload with an API token has none, and PyPI then shows "Loss of provenance" for that release, permanently (1.8.3).
  Before any token upload, say this to the founder in so many words and get the decision after it. The publish job
  sets `attestations: true` and fails if PyPI shows no provenance for an uploaded file.
- **Nothing private.** No credentials, no internal paths, no server details, nothing about systems
  outside this repository.

## Yearly data checks

- **December:** the exchanges publish next year's holidays. Add the year in the shared data repository from the
  circulars of NSE, NSE Clearing, BSE and MCX, read from the exchanges, and bundle it in a release.
- **Second week of January:** 1 February is the Union Budget day. The exchanges announce a special or changed session
  for it close to the date, also when it falls on a weekend or a holiday. Check their circulars for the 1 February
  timings and add the session to the shared data when it is notified (owner instruction, 26 December 2026).
- **When Muhurat timings are notified** (usually October): replace the year's Muhurat announcement, which has no
  session, with the notified sessions.

Run tests offline. POSIX: `AION_IN_CALENDAR_OFFLINE=1 python -m pytest -q`.
For native Windows library/artifacts use scripts/verify_release_artifacts.py
with --scope library; scheduler lifecycle is a separate gate. No CI push or
publication is authorized by these commands.
