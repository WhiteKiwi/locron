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
   audit and all Unix test coverage. Do not introduce a different CI tier policy in
   this platform-only change unless separately adopted by owner and reviewed.
3. **Qualification and required-rule transition.** Verify: exact reviewed source,
   syntax/policy fixture tests, actual ordinary non-Windows PR required jobs and
   release snapshot/audit checks; no Windows execution. Current rule set 21282730
   requires Windows lint foundation plus ten non-Windows contexts. Do not fake
   Windows success or use admin bypass. If its retired check blocks merge, obtain
   explicit reviewed root approval for narrow removal only after exact candidate's
   non-Windows PR results and current signed base's non-Windows results are proven.
   Maintain strict, deletion, integration IDs and every non-Windows context. Exact
   signed main must then pass normal non-Windows CI; no tag/release/deploy here.
   Preserve prior run and rule data, stop if checks fail or current policy drifts.
   Close issue once actual normal source integration and rule readback are accepted.
