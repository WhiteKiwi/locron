# Defer Windows platform support (2026-12-27)

Owner explicitly requested Windows support be dropped for now at 18:24 KST. Signed
base `13afdccc3a29b735276ddbbfc4d14293a87e6f17`; current main CI run
[52083967133](https://github.com/WhiteKiwi/locron/actions/runs/52083967133) failed
Windows MSRV caller recovery and dependent Windows lint. The previous proposed
fixture correction #213 is superseded, with failure preserved, no code/PR/rerun.
Latest published release is v0.9.6; v0.10.0 Windows distribution was planned, not
released. No historical tag/artifact alteration.

## Implementation handoff

1. **Review platform scope and source policy.** Verify: SPEC supersedes Windows
   support, this plan and Implementation agree, parent reviews issue and exact
   source before independent development. Keep existing macOS/Linux architectures,
   no Windows distribution or active support. Retain historical source/docs and any
   dormant guarded implementation where deletion is unnecessary; explicitly mark
   non-operating history. Do not undertake broad runtime/security changes.
2. **Remove active Windows workload and future distribution.** Verify: CI caller,
   reusable PR-fast jobs, selector/aggregate and release CI inventory/tests have no
   Windows jobs or expected success/skip, retain all non-Windows checks and high-risk
   qualification. Remove/disable Windows-only workflow entrypoints (probes, paired
   manifests) by removing active triggers, without pretending successful checks.
   Release workflow builds the existing four macOS/Linux archives and Linux
   packages, no Windows build/manifest/upload/install.ps1/uninstall.ps1; update
   `release-assets.py` and publication fixtures so future versions require exact
   Unix inventory, refuse unexpected Windows assets, preserve historical tags and
   immutable-release verification. Remove active Windows-only test workflows from
   ordinary execution; historical offline source/fixtures may remain inert. Align
   current README/INSTALL/RELEASE/WINDOWS_DISTRIBUTION support/install guidance and
   related public-facing platform claims, without removing old records or requiring
   Windows compile/test. Preserve exact source/signing/checksum, artifact provenance,
   audit and all Unix test coverage. The owner separately adopted the light PR/main and manual full release model at 18:24:55 KST; the coherent CI tier transition below is in scope.
3. **Qualification and required-rule transition.** Verify: exact reviewed source,
   syntax/policy fixture tests, actual ordinary non-Windows PR required jobs and
   release snapshot/audit checks; no Windows execution. Current rule set 21282730
   requires Windows lint foundation plus ten non-Windows contexts. Do not fake
   Windows success or use admin bypass. If its retired check blocks merge, obtain
   explicit reviewed root approval for narrow removal only after exact candidate's
   non-Windows PR results and current signed base's non-Windows results are proven.
   Maintain strict, deletion, integration IDs and every non-Windows context. Exact
   signed main must then pass ordinary non-Windows fast CI; no tag/release/deploy here.
   Preserve prior run and rule data, stop if checks fail or current policy drifts.
   Close issue once actual normal source integration and rule readback are accepted.

## Coherent CI tier amendment (owner 18:24:55 KST)

Ordinary PR and signed-main CI run quick deterministic checks, preserving full
security audit requirements and exact source binding. High-risk affected integration
results are provided by development at the exact PR revision; no automatically
repeated all-platform campaign by default. Unknown paths select the conservative
complete quick inventory, not a false empty selection. A single fail-closed stable
required aggregate records selected success, missing/failure/cancel and expected
skip under actual event/selection. Exact prior source evidence is not a substitute
for a newly affected integration.

Release is explicitly manually dispatched on the exact immutable release tag, no
automatic tag/push deployment. A same-candidate reusable full qualification gate
runs all retained macOS/Linux platform, MSRV, lint, frontend, installer and source
package jobs, with a strict aggregate checking all their success before any artifact
work. Require audited exact repo/tag/commit/current main ancestry, preserving
version/source identity and release hardening; do not allow a general arbitrary
ref override. No stale main fast status may satisfy full qualification. Build once
per supported target, preserve exact artifact/provenance validation, signing and
publication/replacement safeguards; no live release during this PR. Keep audit as
an independent normal security gate. Existing deliberate exclusions/negative
controls remain; retired Windows-only tests are not active.

Transition exception for this policy change: preserve the old required non-Windows
contexts until an actual exact candidate full non-Windows qualification is accepted
through an ordinary supported event (one run only; no Windows work). Parent reviews
exact status identities and accepts minimal active ruleset successor only after
that proof: `PR fast required` (or a precisely equivalent stable aggregate) for
future routine PRs, preserving strict/deletion/no bypass and any separate security
checks. New signed-main fast must pass. Do not use skipped/missing Windows jobs as
success or change the ruleset merely to unblock unqualified code. If candidate
full proof cannot be obtained under current requirements, HOLD for the exact
policy transition rather than invent a bypass.
