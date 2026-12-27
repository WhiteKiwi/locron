# locron Specification

## Status

Frozen on 2026-08-21 after interactive product review. Changes to this document represent a change in product scope or behavior and must precede implementation changes.

Amended 2026-08-23: version reporting honors the machine-readable output contract.
Amended 2026-08-23: installation channels and self-update added; package-manager publication removed from out-of-scope items.
Amended 2026-08-23: daemon service installation and automatic startup added; operating-system service installation removed from out-of-scope items.
Amended 2026-08-24: export job selection and URL import added.
Amended 2026-08-24: human output contract added — human mode renders readable per-command forms instead of machine JSON (issue #4).
Amended 2026-08-24: the human table form fits the terminal width on a terminal; full values remain available through the detail report, machine output, and a no-truncation rendering flag.
Amended 2026-08-24: documentation-facing product positioning prioritizes explainability, real-world scheduling semantics, and safe automation surfaces.
Amended 2026-08-24: a consolidated job explanation reports current scheduling facts, the latest run, and the latest anomalous run.
Amended 2026-08-24: automated Homebrew publication preserves formula guidance literally and produces a style-clean formula.
Amended 2026-08-24: one-time jobs may opt into automatic soft deletion after their scheduled run reaches a terminal outcome.
Amended 2026-08-25: the completed local dashboard is prepared as a documented v0.8.0 release, and the maintained Locron agent workflow is aligned with the released command surface.
Amended 2026-08-25: crates.io source installation is added as an optional Rust-user distribution channel with package-manager-consistent update ownership.
Amended 2026-08-25: terminal-width fitting extends from the human `list` table to the human `history` table.
Amended 2026-08-25: dashboard lifecycle output and stale dashboard detail routes receive complete human-readable fallbacks.
Amended 2026-10-03: planned Windows installations include an internal windowless service launcher and confirm the complete installed pair and requested automatic startup before reporting completion.

Repository workflow note (2026-10-02): execution planning and progress move to Project-only draft
tickets. This administrative migration changes no Locron product behavior, platform support, or
release scope. Existing task requirements, verification criteria, completion states, and historical
evidence must be preserved; creating repository issues is outside this migration.

Repository workflow amendment (2026-10-03): maintainer execution planning, Verify criteria and
progress return to repository Issues. Preserve every Project task and its completion evidence,
reuse matching existing Windows issues, and close the private Project after verifying the
migration. This supersedes the 2026-10-02 tracking policy without changing product behavior,
platform support or release scope. Completed task history remains completed.

## Goal

Build a local-first job scheduler that lets one user register, inspect, run, and manage scheduled work consistently on macOS and Linux. Windows support is deferred until a separately approved future milestone.

The product should retain the simplicity of cron while making execution behavior observable and explicit. A user should be able to understand what was scheduled, when it was expected to run, whether it actually ran, and why it did not run without consulting operating-system-specific scheduler files or logs.

locron owns scheduling and execution semantics itself. It is not a management wrapper that translates individual jobs into cron, launchd, or systemd schedules. Operating-system service managers may keep locron available, but they do not become job-level scheduling backends.

## Product Positioning

The primary product message is **“Cron that explains itself.”** locron is an observable local scheduler, not merely a friendlier syntax for operating-system cron. Its leading user benefit is that a person can inspect the scheduler's durable facts and understand why work ran, did not run, or is not currently eligible.

Product documentation presents capabilities in this order:

1. Explainability: preview, history, captured output, job and run explanations, and health diagnostics.
2. Real-world reliability: explicit missed-run and overlap policies, durable occurrence identity, bounded catch-up, and restart or crash recovery.
3. Safe automation: machine-readable output, non-mutating dry runs, and optional agent-facing surfaces that reuse the same validation and durable application semantics.
4. Implementation evidence: local storage, transactions, process supervision, and similar internals support the reliability claim but do not lead the product story.

Documentation examples must reflect commands and human output that exist in the current release. They must not imply that locron directly observes machine sleep state when it only has durable schedule cursors, daemon lifetime facts, and reconciliation events, and they must not present planned diagnostic commands or richer decision traces as shipped features.

## Product Principles

- Local-first: schedules and execution history belong to one machine and one user.
- Predictable: missed schedules, overlapping runs, timeouts, retries, and manual triggers have documented behavior.
- Observable: every attempted, skipped, cancelled, or interrupted run can be explained.
- Safe by default: concurrency and retry behavior must not create accidental duplicate work.
- Portable: the same user-facing behavior is available on supported platforms under their explicit OS contracts.
- Independently useful: the command-line scheduler is complete without a web viewer, MCP integration, or desktop application.

## Completion Criteria

The first program milestone is complete when all of the following can be observed on both macOS and Linux:

1. A user can register exactly one of a calendar schedule, fixed interval, or one-time schedule for a job.
2. A user can register process and HTTP work without editing operating-system scheduler configuration.
3. New and updated jobs are recognized without restarting the scheduler.
4. A user can list, inspect, update, enable, disable, remove, and manually trigger jobs.
5. A user can preview future scheduled times before enabling a job.
6. Each scheduled occurrence receives a durable identity before execution begins.
7. Each run exposes its scheduled time, actual start and finish times, trigger source, outcome, duration, and captured output.
8. Long-running work is subject to a configurable timeout and cancellable as a process tree.
9. Overlapping and missed occurrences follow explicit per-job policies.
10. Failure retries occur only when explicitly configured and are visible as attempts of the same run.
11. One-time jobs cannot execute more than once merely because the scheduler restarts.
12. Restarting after an unclean shutdown produces an explainable terminal or recoverable state for previously active runs.
13. Invalid schedules and conflicting options are rejected before they can become active.
14. Stored state survives scheduler restarts and schema upgrades.
15. Automated tests cover time progression, sleep or downtime recovery, daylight-saving transitions, overlap, timeout, cancellation, retry, and unclean restart behavior.
16. A user can simulate a mutation or manual run without changing durable state, and can ask why a job or run is in its current state without enabling debug logs.
17. A user can request one consolidated explanation of a job's current scheduling state, latest run, and latest anomalous terminal run without assembling those facts from several commands.
18. A user can discover, start, authenticate to, and safely manage Locron through the optional loopback-only dashboard from the primary product documentation.

## In Scope

- Supported per-user operation is macOS and Linux only. Windows support is deferred until a separately approved future milestone.
- One local machine and one user account per scheduler instance.
- Calendar schedules using standard five-field cron expressions.
- Fixed intervals with second-level duration units.
- One-time schedules using unambiguous ISO 8601 timestamps.
- Per-job time zones.
- Direct process execution and explicitly requested shell execution as distinct target modes.
- HTTP request execution.
- Job metadata including stable identity, unique name, description, and tags.
- Enable, disable, update, remove, manual trigger, history, log, and cancellation operations.
- Explicit overlap, missed-run, timeout, and retry policies.
- Global and per-job concurrency limits.
- Durable local state, execution history, and bounded log retention.
- Machine-readable command output for automation.
- Export and import for backup, migration, and command sharing, including selection of a job subset on export and import from a URL.
- Diagnostics that explain effective paths, environment, scheduler health, and invalid jobs.
- An optional loopback-only web dashboard and authenticated local management API that reuse the scheduler's validation, redaction, and durable application semantics.
- An optional local Model Context Protocol surface and maintained agent workflow that reuse the same safe application boundary.

## Out of Scope

- Distributed scheduling or remote workers.
- Multi-user or system-wide scheduling.
- Workflow graphs, job dependencies, and business calendars.
- Long-running service supervision.
- Container orchestration.
- Natural-language schedule parsing.
- Built-in secret management.
- Importing only a selected subset of jobs from an export document.
- A hosted, remotely exposed, or multi-user web control plane.
- Agent behavior that bypasses Locron validation, dry-run support, redaction, or the user's explicit authorization.
- A desktop application.
- Operating-system service installation beyond the per-user registration and startup described in Daemon Service Installation, such as system-wide units, multi-user services, or container-supervisor integration.

The excluded delivery surfaces may influence compatibility boundaries, but they are not acceptance criteria for the first program milestone.

## Dashboard Release and Discoverability

The first public dashboard release is a backward-compatible feature release. Its version, release notes, installation channels, primary product documentation, and maintained agent workflow describe one consistent shipped surface.

Primary documentation must give a new user a short, copyable path from installation to starting the dashboard, obtaining or re-displaying the local token, authenticating, and understanding that the server is loopback-only and off by default. It must introduce the dashboard as an optional way to inspect and manage the same durable jobs, runs, settings, and diagnostics as the command line, not as a separate scheduler or remote control plane.

Dashboard lifecycle commands obey the same output-mode boundary as the rest of the CLI. In default human mode, `dashboard token` prints labeled, copyable access facts rather than a JSON object; `--json` remains the only machine envelope. The other dashboard lifecycle commands are audited against that boundary so none silently falls back to serialized objects or arrays.

Successful authentication preserves an explicitly addressed dashboard route. If that route names a job or run that no longer exists, the dashboard renders a complete not-found state that names the missing resource category, explains that it may have been removed, and offers a direct route back to the applicable collection. A raw identifier or API error string alone is not an acceptable page state.

The maintained Locron agent workflow must discover the installed command surface before using dashboard lifecycle commands, treat dashboard service registration and token reset as explicit mutations, avoid exposing tokens, and preserve the existing dry-run and exact-target verification rules. If that workflow changes for this release, its generated platform packages must remain synchronized and pass their repository's validation before publication.

The release is complete only when the feature branch is reviewed and merged, the versioned release tag points at the reviewed merge result, all required continuous-integration and release jobs succeed, published artifacts and release notes identify the same version, and the supported package update path has completed or reports an actionable failure.

## Installation Channels

A user can install a working prebuilt locron on macOS and Linux without Homebrew, without any developer toolchain (no Xcode Command Line Tools, no Rust), and without administrative privileges. This channel exists so that a machine whose package manager or toolchain is unavailable or outdated can still install and update locron cleanly.

- A single shell command retrieves and executes an official installer that selects the correct published release archive for the machine's operating system and CPU architecture.
- The installer verifies the selected archive against the checksums published with the release before installing anything.
- The default install location is inside the user's home directory and requires no elevated privileges. An explicit alternative prefix is supported.
- After installing, the installer tells the user how to run locron, including any path adjustment the default location requires.
- The installer is repeatable: running the same command again replaces the binary with the latest published release. Installing a pinned version is also supported.
- The installer reports actionable errors for unsupported platforms, failed downloads, checksum mismatches, and unwritable install locations, and it does not require or modify a package manager.
- Homebrew remains a supported channel with its own update path. A script-installed and a Homebrew-installed locron may coexist on one machine; each channel updates through itself.
- Rust users may install the same `locron` binary from crates.io with `cargo install --locked locron`. This source-build channel requires the documented supported Rust toolchain, does not register a daemon or dashboard service automatically, and is secondary to the prebuilt installer and Homebrew paths for general users.
- A crates.io-installed locron is updated and removed through Cargo. Built-in self-update must refuse to replace a Cargo-managed binary and must provide the exact Cargo update command, while Locron's per-user daemon and dashboard registration commands remain available because Cargo does not manage those services.
- Every published crates.io version is built from the same reviewed release revision and reports the same version as the GitHub release. Publication includes every required workspace package in dependency order before the user-facing `locron` package, and a partial publication reports an actionable failure without moving the Git tag or overwriting an existing registry version.
- Automated Homebrew publication must preserve the formula's package-manager marker guidance and service-upgrade caveats exactly as authored, without interpreting documentation text as shell commands, and the generated formula must pass the tap's syntax and style checks.
- A built-in self-update subcommand replaces the running locron with the latest stable release, selected and verified exactly as the installer verifies downloads, and reports the current and new version before replacing. The standalone installer writes a versioned ownership receipt bound to the installed executable so this update path can be identified positively.
- Self-update manages only a receipt-bearing standalone installation. Cargo, Homebrew, deb/rpm, source builds, manually copied tarballs, and an older receipt-less standalone installation are never overwritten by inference; self-update refuses with guidance for the applicable installation path, including rerunning the standalone installer to adopt an older script installation.
- A failed or interrupted update must leave the existing binary installed and working. Update failures and permission problems produce actionable errors.
- Selecting a pinned version remains an installer function; self-update always moves to the latest stable release.

## Daemon Service Installation

A user can install locron and have the scheduler running without learning how their operating system supervises background services.

- Installing through the script installer registers and starts the daemon automatically, without administrative privileges, so schedules take effect immediately without a manual start step. An installation can explicitly decline service registration.
- The registration is a built-in locron operation that knows the installed binary's location. Repeating it refreshes or repairs the registration and is safe while a daemon is already running.
- On macOS the service is a per-user LaunchAgent. On Linux it is a systemd user unit inside the user's login session.
- The script installer attempts the Linux registration and, when the environment has no systemd user session, completes the installation successfully with explicit guidance for registering and starting the daemon. Linux package installations (deb/rpm) never register automatically and always print that guidance.
- Homebrew installation ships the service definition so the package manager's own service mechanism can start and supervise the daemon, and installation does not start it automatically. Package-manager-managed services follow the package manager's start, stop, and update behavior.
- On Linux the daemon stops at logout and starts again at the next login. Work missed while the daemon was unavailable is reconciled under the missed-run policy when it next starts. Keeping the daemon running after logout is documented as an optional operator step, not an installer behavior.
- Where locron manages the registration itself, a built-in removal operation unregisters the service without removing the binary.
- The service keeps the locron daemon itself available, restarting it when it stops unexpectedly. It never becomes a job-level scheduling backend.
- Starting the registered service never creates a second scheduler for one state directory; the existing single-owner guarantee still applies.
- When an update replaces the binary, a running daemon keeps the old code until it restarts. Where locron manages the registration itself, the update refreshes the registration and restarts the daemon under ordinary graceful-shutdown rules so the new version takes effect.

## Required Policy Vocabulary

The product must describe independent policies for:

- What happens when an occurrence becomes due while a previous run is active.
- What happens when an occurrence was missed while the scheduler or machine was unavailable.
- How late an occurrence may start and still be useful.
- Which failures are eligible for retry and how retry delays are calculated.
- Whether a manual trigger returns immediately or waits for completion.
- How active runs are classified after scheduler termination or machine restart.

The term “fire-and-forget” must not be used as a persisted execution policy because it conflates caller waiting, durable queuing, process supervision, and result tracking.

## Schedule Semantics

Each job has exactly one schedule:

- A standard five-field cron expression with minute-level resolution.
- A fixed interval with second-level duration units.
- An unambiguous one-time ISO 8601 timestamp that includes an offset.

Calendar schedules support standard cron aliases and use traditional cron matching when both day-of-month and day-of-week are restricted. Each calendar schedule has either a symbolic system-local time zone or a fixed IANA time zone. A system-local schedule follows changes to the machine time zone; a fixed IANA schedule does not.

During a daylight-saving transition, a nonexistent local wall-clock time is skipped and a repeated wall-clock time produces one occurrence. This favors duplicate safety over matching the same local clock value twice.

A fixed interval is calculated from a durable anchor, not from the previous run's completion time. The default anchor is the time at which the schedule is created. Disabling and re-enabling a job does not move the anchor. A manual trigger does not move any schedule or affect its next occurrence.

A one-time schedule becomes disabled after its scheduled occurrence is resolved. Its definition and history remain available, and manual triggers remain possible. Removing the definition is a separate explicit operation.

`locron add` and `locron update` accept `--delete-after-run` only with an `--at` schedule. It selects automatic removal of the job definition after the one scheduled run reaches a terminal outcome, including all configured retries. The job is soft-removed atomically with that terminal transition, so it no longer appears in `list --all`, cannot be enabled or manually run, and its name becomes reusable. Manual runs never consume this action. Disabling a job before its scheduled occurrence leaves it intact. `--delete-after-run` does not delete run metadata or captured output; normal retention remains the only mechanism that removes those records.

Editing a schedule affects future occurrences only. It does not mutate runs that have already received durable identities.

## Overlap Semantics

Each job selects one of three overlap policies:

- `skip`: while a run is active, each newly due occurrence is recorded as `skipped_overlap`. This is the default.
- `replace`: request termination of the active process tree, wait through the normal termination grace period, and start the newest occurrence only after termination is confirmed. If termination cannot be confirmed, the replacement does not run concurrently and ends in an explainable failure state.
- `allow`: make concurrent occurrences eligible for execution, subject to per-job and global concurrency limits.

Overlap policy applies to scheduled and normal manual occurrences, including a new normal occurrence that becomes due while catch-up work is active. Members already selected into the same bounded catch-up batch remain durable queued work and are not discarded merely because another member of that batch is active. The first stable interface does not provide a force option that silently bypasses the selected policy or concurrency admission.

Every due occurrence must remain explainable as executed, skipped, or otherwise terminal. No overlap queue is supported in the first stable interface.

## Missed-run Semantics

An occurrence is missed when its scheduled time passes without a run being created because the machine was powered off or asleep, the scheduler was stopped, or the job was disabled. Each job selects one missed-run policy:

- `skip`: do not execute missed occurrences. This is the default for calendar and fixed-interval schedules.
- `latest`: create one catch-up run representing the latest eligible missed scheduled time. This is the default for one-time schedules.
- `all`: create eligible missed occurrences in chronological order as a bounded catch-up batch.

Each job may define a start deadline that excludes occurrences older than the allowed lateness. One-time schedules have no default deadline. An `all` batch defaults to at most 100 occurrences and may be configured from 1 through 1,000. If more occurrences are eligible, the newest bounded window is retained and executed in chronological order. Omitted and skipped ranges are represented by summary events containing their count and time range instead of unbounded per-occurrence rows.

Missed-run selection happens before overlap admission. A selected catch-up batch is a durable queue and its members run in scheduled-time order. If a new normal occurrence becomes due while a catch-up member is active, the job's overlap policy controls that new occurrence: `skip` discards it, `replace` terminates the active catch-up run before starting it, and `allow` permits it subject to concurrency limits.

Every scheduled occurrence is uniquely identified by job identity, schedule revision, and scheduled time. Restart, reconciliation, or a backward clock adjustment must not create the same occurrence twice.

## Retry Semantics

A retry is another attempt of the same durable run and scheduled occurrence, not a new run. Each attempt retains its own timing, outcome, exit or HTTP status, and captured output. A run exposes both its final outcome and the complete ordered attempt history.

Automatic retry is disabled by default. A job may request up to 10 retries in addition to the initial attempt. Retry delay defaults to 10 seconds with exponential backoff capped at five minutes. Fixed backoff is also supported. Random jitter is not part of the first stable interface.

By default, only known execution failures are eligible:

- A process exits with a non-zero status.
- An HTTP request fails because of a connection, name-resolution, or transport error.
- An HTTP response has status 408, 429, or a 5xx status.

Cancellation, overlap replacement, invalid execution configuration, and an outcome made unknown by scheduler termination are never retried automatically. Timeout is not retryable by default but may be explicitly selected by the job.

Timeout applies independently to each attempt. Retry delays and repeated attempt time are not included in one total-run timeout. A run waiting for its next retry remains active for overlap purposes. A scheduler restart preserves a retry that was durably scheduled after a known failure, but it must not synthesize a retry for an attempt whose outcome is unknown.

The start deadline decides whether a newly due occurrence may begin its first attempt. Once a run has
started and a known retry has been durably scheduled, that retry remains eligible after its original
occurrence passes the start deadline. It is still subject to cancellation and ordinary global and
per-job admission. This prevents the meaning of an accepted run from changing while it waits for an
explicitly configured retry.

Retries do not move or recalculate the job's normal schedule.

## Manual-run Semantics

A normal manual trigger snapshots the current job definition, creates a durable manual run, prints its run identity, and returns after enqueue. Successful submission means the durable request exists; it does not mean the target has completed successfully. Submission remains possible while the scheduler is offline, and the result must clearly expose that the run is queued without an active scheduler.

An optional wait mode follows output through all attempts and returns a status representing the final target outcome. Wait mode changes only caller attachment and does not create a different execution policy. Terminal disconnection or interruption of the waiting client does not cancel the durable run; cancellation is a separate explicit operation.

A disabled job remains manually runnable. A manual trigger does not move the normal schedule and does not consume a one-time scheduled occurrence. Manual runs obey the job's overlap policy and ordinary concurrency admission. Human-readable and machine-readable submission output both include the run identity.

## Concurrency Semantics

The scheduler admits at most 16 active attempts globally by default. The configured limit may range from 1 through 64 and applies uniformly to process, shell, HTTP, retry, manual, and catch-up work. Recovery does not receive a separate execution pool. A running scheduler applies a durable limit change to its next admission decision without restart. Reducing the limit does not terminate attempts that are already running; while the active count is at or above the new limit no additional attempt is admitted. Increasing the limit makes the additional capacity available without restarting the scheduler.

Global capacity exhaustion leaves an otherwise eligible durable run queued rather than discarding it. A queued run counts as active for same-job overlap decisions so global pressure cannot create an unbounded same-job queue.

Jobs using `skip` or `replace` have an effective per-job concurrency of one. Jobs using `allow` default to two and may configure a value from two through the current global limit. Once that per-job limit is reached, a new normal occurrence is recorded as skipped for concurrency rather than queued without a bound. A bounded catch-up batch selected by missed-run `all` remains the explicit exception and is processed in scheduled-time order.

## Process and Shell Targets

Direct process execution is the default process target. The executable and each argument are stored as an explicit argument vector and are not interpreted for pipelines, redirection, globbing, variable substitution, command chaining, or home-directory expansion.

Shell execution is a distinct, explicitly requested target. It stores one command string and defaults to predictable platform shell execution: POSIX shell on macOS/Linux and cmd.exe on Windows, rather than implicitly selecting the registering terminal's shell or interactive configuration. A job or global setting may select another absolute shell executable under the platform's invocation contract.

The default working directory is the absolute current directory at registration. An explicitly supplied working directory is expanded and normalized at registration. A missing working directory at execution is a non-retryable configuration failure.

An executable containing a path separator is normalized against the job working directory at registration and persisted as an absolute path. A bare executable name remains bare. It is validated at registration when possible and resolved at execution against a locron-owned, inspectable effective path. Initial setup seeds the global execution path from the invoking terminal, jobs may override it, and the daemon service manager's implicit environment is not the source of truth. Each run snapshot records the absolute executable actually selected before spawn. Diagnostics expose the effective path and current resolution results.

## Execution Environment

Execution does not inherit the daemon's complete environment. A minimal operating-system environment supplies home, user identity, locale, and temporary-directory values. The locron-owned global execution path is then applied, followed in order by global environment values, a job environment file, job inline values, and reserved run metadata. Later layers override earlier layers.

Inline non-secret values are supported and persisted as plaintext user-local configuration. Values are preserved in immutable run configuration but are redacted from normal list, inspection, log, diagnostic, and export output. Exporting values requires an explicit acknowledgement.

An environment-file target is normalized to an absolute path and read at execution. Its contents are never copied into job or run records. A missing, unreadable, or malformed file is a non-retryable configuration failure. Diagnostics warn when file permissions are broader than the current user. The runtime may retain a content hash for audit without retaining the content.

Reserved `LOCRON_*` names cannot be supplied or overridden by user configuration. Each attempt receives at least job identity, run identity, nominal scheduled time, trigger source, and attempt number through reserved values.

Built-in encryption, key management, and secret-provider integration are out of scope. Documentation must state that inline values, process arguments, and shell command strings are plaintext local configuration. locron does not emit environment values itself, but it cannot prevent a target from writing sensitive data to captured output.

## HTTP Targets

An HTTP target uses an absolute HTTP or HTTPS URL and one of GET, POST, PUT, PATCH, DELETE, or HEAD. Relative routes and an implicit base URL are not supported. A response status from 200 through 299 is successful by default; jobs may add explicit successful status values or ranges.

A request may use one inline body, one runtime body-file reference, or a JSON convenience form, and these forms are mutually exclusive. Inline bodies are plaintext job configuration. A body-file path is normalized to an absolute path and its content is read only at execution. Missing or unreadable request files are non-retryable configuration failures.

Headers may use inline non-secret values or source their value from the effective execution environment. Sensitive request values are redacted from normal output. Response headers are not retained by default. The run captures response status, content type, and response body under the ordinary output-retention limits.

Redirect following is disabled by default and may be explicitly enabled with a maximum of 10 redirects. Sensitive headers are not forwarded across origins. TLS certificate verification is mandatory in the first stable interface; local cleartext development targets may use loopback HTTP.

Attempt timeout covers the complete HTTP request. Transport and name-resolution errors, status 408, status 429, and 5xx statuses use the approved known-failure retry semantics. Other 4xx statuses fail without default retry. Oversized response output is truncated for storage without changing the success decision.

## Execution Lifecycle and Crash Recovery

Run lifecycle distinguishes queued, starting, running, and retry-wait states from terminal success, failure, timeout, cancellation, overlap skip, concurrency skip, and interrupted-unknown outcomes.

Each attempt has a 60-second timeout by default. A job may select another duration or explicitly remove the timeout. Process and shell attempts run in their own process-tree boundary: a process group on Unix and an owned Job Object on Windows. Timeout, cancellation, and overlap replacement request bounded cooperative termination where supported, wait five seconds by default, and then force termination if necessary. Completion is not reported until tree termination is confirmed. A Unix descendant that deliberately escapes the process group is outside that platform's guarantee; the Windows boundary is established before target code executes.

On normal scheduler termination, new admission stops and active attempts receive 30 seconds by default to finish naturally. Remaining process trees then follow the ordinary platform termination sequence. Confirmed termination is cancellation; an unconfirmed outcome is interrupted-unknown.

A run and its scheduled occurrence identity are durable before process or HTTP execution begins. After an unclean scheduler lifetime ends, every stale non-terminal attempt owned by that lifetime becomes `interrupted_unknown`. The scheduler does not infer success, failure, or cancellation; does not automatically retry the unknown outcome; and does not reattach to or signal a stale recorded process identity after restart.

If process-group termination cannot be confirmed, locron keeps the run in an active-blocking
quarantine because the target may still be executing. Ordinary cancellation cannot silently clear
that uncertainty. The operator may explicitly acknowledge the exact quarantined run identity and
accept that risk; this atomically records an acknowledgement event, finishes the run as
`interrupted_unknown`, and releases later same-job work without inspecting or signalling the
recorded PID or process group. Acknowledgement is valid only for that quarantine state. Omitting the
acknowledgement, acknowledging another state, or repeating an already completed acknowledgement is
an actionable stable conflict rather than a successful no-op.

Durable occurrence uniqueness prevents a restart from creating the same scheduled occurrence or one-time run again. This does not promise exactly-once external side effects. Targets may use the reserved run identity as an idempotency key when they need stronger protection.

## Inspection and Diagnostic Semantics

Mutating commands and manual execution support a dry-run mode. A dry run performs parsing, normalization, validation, schedule calculation, target/path resolution when safely possible, and a current admission simulation, but does not mutate durable state, create a run identity, signal a process, execute a command, or issue an HTTP request. Its result is explicitly a point-in-time simulation and does not reserve future capacity.

A dedicated explanation command reports why a job is or is not eligible, its next occurrence, applicable missed-run and overlap decisions, current concurrency blockers, daemon availability, and redacted target resolution. The same command can explain a run from its durable snapshot, attempts, events, supersession, and terminal reason. Explanations use durable facts and current calculations rather than requiring debug logging.

A broader job explanation is available for a live job by name or identity. It summarizes the job's schedule and next occurrence, its current eligibility and daemon availability, its most recent run of any state, and its most recent anomalous terminal run. An anomalous run is any terminal run whose final state is not successful, including failure, timeout, cancellation, overlap or concurrency skip, and interrupted-unknown outcomes. If the latest run is also the latest anomaly, both sections may identify the same durable run. Missing run history or missing anomaly history is stated explicitly.

The consolidated explanation orders runs by durable request time and identity, carries canonical run identities, trigger and nominal-time facts, timing and duration when known, final state, and a durable terminal reason when one exists. It does not infer machine sleep or another cause that was not recorded. It is a readable summary rather than a replacement for the detailed job and run explanation commands; the run identity lets a user request the full event and attempt trace when needed. Human and machine-readable forms expose the same redacted facts.

Verbose output adds user-facing decision context without changing command behavior. Debug output emits developer-oriented operational traces to standard error. Neither mode may reveal configured environment values, sensitive headers, body content, or other redacted values. Machine-readable standard output remains a single valid result independent of diagnostic verbosity.

The program reports its own version on request through the standard `-V` and `--version` flags, and version output honors the machine-readable output contract. Version reporting requires no state directory or daemon and succeeds without them.

## Human Output Contract

Machine-readable output is the compatibility surface; human output renders the same facts for reading in a terminal. With the human format selected, every command renders one of the following forms, never a machine serialization:

- **Table** — `list` (one row per live job) and `history` (one row per run) render an aligned table with a header line and one left-aligned row per record in the command's documented order. The header prints even when no record exists. Identifiers may be abbreviated inside the table only; copyable output always carries the full identity.
- **Table width** — on a terminal, when a table would exceed the terminal width, `list` truncates `TARGET` and `history` truncates `TRIGGER`, marks truncation with a trailing ellipsis, and keeps every other column intact. When standard output is redirected or piped, no truncation occurs and every value prints in full, so scripts and automation always receive complete values. Each table's rendering flag restores full-width values on a terminal; the dedicated job detail report and machine-readable output also retain complete values. Column fitting uses character display width, never byte length. Machine-readable output is unaffected.
- **Confirmation lines** — commands that change state (`add`, `update`, `enable`, `disable`, `remove`, `run`, `cancel`, `config set`, `config unset`, `import`, `prune`) print one or more short lines naming the affected identity, the action taken, and the resulting facts that matter, such as the new run identity or the affected counts. A dry run states explicitly that nothing changed.
- **Report** — `show`, `why`, `explain`, and `doctor` render labeled sections: one field per line, grouped under short section headers, so an explanation reads top to bottom. Unknown facts are stated as unknown rather than inferred. The consolidated job explanation keeps current scheduling facts, latest-run facts, and latest-anomaly facts in distinct sections.
- **Value list** — `preview` prints a context line naming the schedule followed by one occurrence per line.
- **Bare document** — `export` keeps the existing bare export document, suitable for redirection.
- **Streams** — `logs`, `run --wait`, and the daemon keep their streamed output forms.

All human forms honor the existing redaction rules: no configured environment value, sensitive header, body content, or other redacted value appears in any rendering, at any verbosity. Human output for these commands never presents escaped JSON strings, nested objects, or arrays — those are machine forms. Verbose and debug context go to standard error and never change the facts standard output carries.

## Export and Import Semantics

Export produces one typed, versioned document containing global settings and the selected jobs' normalized current definitions. Import applies a complete document atomically under the validation, redaction, plaintext-acknowledgement, resolution, and rollback rules defined for the export and import commands.

A user can export the complete job set or a chosen subset:

- Without an explicit selection, export follows the invocation context. In an interactive terminal, a selection interface lists every job, initially all selected, and lets the user choose which jobs to include. In a non-interactive context — no terminal, output redirected or piped, or an environment that declares the invocation non-interactive — export includes every job without prompting.
- An explicit selection by job name or tag exports exactly the matching jobs and never prompts, in any context. A selection that matches no job is rejected before any output is produced.
- The selection interface renders outside standard output. In every mode standard output carries only the export document, so redirection and machine-readable output remain single valid results. Machine-readable output never presents a selection interface and, without an explicit selection, exports the complete job set.

Import accepts a local path or an absolute HTTP or HTTPS URL and treats both identically after the document is obtained. Import never prompts; a dry run reports exactly which jobs and settings an import would create, update, or leave unchanged without changing durable state. HTTPS fetches use mandatory TLS certificate verification.

An export document describes executable schedules. Importing a document registers work that may run on this machine, whether it arrives as a file or a URL, and carries the same trust boundary as installing a script obtained from the same source. The complete document is validated before any write, and no import can partially apply.

## Retention Semantics

Terminal run metadata is retained for 90 days by default, subject to a secondary cap of 1,000 runs per job and 10,000 runs globally. The first exceeded age or count bound evicts the oldest eligible metadata. Active runs are never pruned, and removing a job, including automatic `--delete-after-run` removal, does not bypass normal retention.

Captured process output and HTTP response bodies are retained for 30 days by default, capped at 10 MiB per run and 256 MiB globally. Per-run overflow does not terminate the target; capture stops with an explicit truncation marker and discarded-byte accounting. Global overflow removes the oldest terminal-run output first while preserving run metadata and the fact and time of pruning.

Cleanup occurs at scheduler startup and periodically in bounded batches. Retention bounds are configurable, important output can be exported, explicit pruning is supported, and diagnostics expose current usage, last cleanup, and truncation or pruning counts.

## Safety and Reliability Constraints

- Exactly-once side effects cannot be promised for arbitrary external commands or HTTP endpoints.
- Duplicate creation of the same scheduled occurrence must be prevented within local durable state.
- Unknown outcomes after a crash must not be retried automatically by default.
- Automatic retry defaults to disabled.
- Overlapping execution defaults to disabled.
- Catch-up behavior must be bounded so waking a machine cannot create an unlimited execution storm.
- Sensitive values must not appear in normal list, inspect, or log output.
- Removing a job must not silently erase its execution history.

## Active Dashboard Run Detail Amendment (2026-08-28)

An active run detail view must progress without requiring the user to reload the route or opt into
basic live observation. After the initial durable snapshot loads, the view automatically follows
that run while it remains non-terminal and reflects run-state transitions, attempt transitions,
and newly captured output in order. The page must make the live connection state visible without
replacing already loaded durable facts with a page-level loading state.

Automatic following stops after the explicit terminal signal and reconciles the complete terminal
run, attempt, explanation, audit-event, and retained-output facts. A user may pause and resume live
following without cancelling or otherwise changing the run. Reconnection must not duplicate output,
and a temporarily lost stream must keep the last durable snapshot visible with actionable status.

Terminal runs remain point-in-time detail views and do not open an unnecessary live stream. A
missing run, an initial request failure, and a stream failure remain distinct states. Existing
authentication, redaction, retention, cancellation, and durable execution semantics are unchanged.

Observable completion criteria:

- Opening an active run reaches its detail surface after the initial detail response and begins
  following it automatically.
- Run and attempt state changes and captured output appear while execution is in progress without a
  route reload or manual follow action.
- The terminal signal closes live following and refreshes all complete durable facts exactly once.
- Pausing, resuming, reconnecting, navigating away, or receiving a duplicate stream frame never
  cancels the run, duplicates output, or updates an unmounted or different run detail view.

## v0.9.3 Patch Release Amendment (2026-08-28)

The completed active run-detail correction ships as patch release v0.9.3. The release contains the
reviewed dashboard behavior above without widening the supported platform, installation, API,
authentication, durable-state, or scheduling contracts.

Observable completion criteria:

- The v0.9.3 version, changelog, immutable tag, published crates, archives, checksums, installer,
  GitHub Release, and Homebrew formula identify the same reviewed revision.
- Tag-triggered release verification passes on every supported release platform before publication
  completes.
- The v0.9.3 changelog describes the active run-detail loading and live-follow correction without
  advertising unrelated CI-only work.

## v0.9.4 Security Patch Release Amendment (2026-09-29)

Publish the already reviewed fix for RUSTSEC-2026-0285 as a new patch version so users of every
supported installation channel can obtain a build with the corrected TLS dependency. This release
does not add or change scheduling behavior, commands, APIs, storage, platforms, or installation
channels.

Observable completion criteria:

- The v0.9.4 executable from each supported installation channel uses the patched TLS dependency
  from the reviewed revision, all published workspace packages identify v0.9.4, and the security
  audit and supported-platform validation pass.
- The version, curated security note, immutable tag, published crates, downloadable archives,
  checksums, installer, GitHub Release, and Homebrew formula identify v0.9.4 consistently.
- The existing v0.9.3 release and tag remain intact; users can obtain the fix by updating through
  their installation channel.

## First feedback triage amendment (2026-09-30)

Improve update reliability and early visibility of incorrectly registered or failing work.
The accepted scope is:

- Self-update accepts the checksum filename forms emitted by the official release pipeline,
  including a leading `./`, while retaining checksum verification and failure atomicity.
  Future releases publish bare checksum filenames so already installed older updaters can
  obtain the correction. Existing versioned release assets remain unchanged.
- Adding or updating a direct-process job, including a dry run, warns when the executable
  cannot be resolved with the effective job environment. The warning is advisory: registering
  a binary that will be installed later remains allowed. A missing `http` executable with a
  method and HTTP(S) URL also offers the correct `--http` selector as a hint.
- The human job list exposes the latest retained run state for each job and clearly distinguishes
  a job with no retained run. Machine output gains the equivalent additive observation.

Consecutive-failure counting is deferred: retention, skipped/cancelled runs, and retry attempts
need a separate product definition. Target-label renaming is also deferred; the warning and
specific selector hint address the demonstrated mistake without broad output churn.
No release publication, installed-binary replacement, or real job/service mutation is included.

Completion requires regression coverage of published checksum forms, advisory resolution and
selector hints, retained latest-run observations, unchanged dry-run state, and existing redaction
and machine-output behavior.

## v0.9.5 feedback correction release amendment (2026-09-30)

Publish the reviewed first-feedback corrections as patch release v0.9.5. This release restores
the standalone update path, adds advisory checks for the existing process-registration contract,
and makes the existing retained run state visible in job lists. It adds no command, scheduling
policy, storage migration, or supported platform.

Observable completion criteria:

- The version, curated release notes, immutable tag, five published workspace packages,
  supported-platform archives, Linux packages, checksums, installer, and Homebrew formula agree
  on v0.9.5 and the reviewed release revision.
- Local release gates, exact-revision hosted CI/Audit, and the tag release workflow succeed.
- Published checksum filenames are bare names accepted by affected older updaters; downloaded
  release archives match those checksums and the matching Homebrew digest.
- Existing versioned assets and tags remain unchanged. Publication does not replace this
  machine's installed binary or modify its live jobs/services.

## Second feedback and macOS background identity amendment (2026-09-30)

Make existing jobs easier to distinguish and investigate macOS background-item identity after
standalone updates. The second feedback confirms the v0.9.5 corrections in the reporter's isolated
profile, including a successful update from v0.9.2; that observation is user-reported evidence.

Accepted scope:

- Human job summaries identify direct-process, shell, and HTTP targets explicitly as `process:`,
  `shell:`, and `http:`. Existing structured target kinds and executable arguments remain intact.
- Updating an already registered macOS service preserves its stable registration when its
  definition has not changed and still restarts it gracefully onto the updated executable.
  Changed definitions, first registration, disabled services, and manually running daemons retain
  their existing supported semantics. Investigate whether this prevents repeated background-item
  notifications or only reduces unnecessary registration activity; do not promise removal of
  historical macOS entries without evidence.
- Establish the signing and developer identity of the official macOS release, distinguish active
  services from historical operating-system records, and document the requirements for a recognized
  developer identity. Do not invent a developer identity or reset unrelated background items.
- Official macOS archives in the next patch release contain Developer ID signed and notarized
  executables with a stable signing identity. Publication fails if either macOS architecture lacks
  a verified signature or accepted notarization. A signing-account identity is not an app bundle;
  the operating system may display the certificate owner's name and retain historical records.
- Add a release verification that exercises a previously affected standalone updater against the
  published release, with isolated job state and no changes to this machine's installed services.

Completion requires consistent human target labels, unchanged machine target contracts and
redaction, service-refresh regression coverage, source-backed findings for notification,
duplicate-item, and signing behavior, and distribution of the reviewed patch with verified macOS
signatures and accepted notarization. Existing versioned assets remain intact. No live job,
installed-binary, system-wide background-item reset, private-key export, or signing-account
enrollment is included.

The selected refresh correction avoids identical registration-file writes and preserves the
existing SIGTERM/KeepAlive restart. Reloading changed service definitions is deferred to a separate
shutdown/reload policy. Signing uses the available Mac signing environment for trusted release
artifacts; it does not add an app bundle or promise that all existing background-item notices cease.

## v0.9.6 macOS identity and feedback correction release amendment (2026-09-30)

Publish the reviewed second-feedback corrections as v0.9.6 across the existing channels. This patch
changes human target summaries, reduces unnecessary registration-file writes, and adds recognized
macOS distribution signatures without changing commands, scheduling, storage, or supported platforms.

Observable completion criteria:

- Versions, curated notes, immutable tag, five registry packages, archives/packages, installer,
  checksums, GitHub Release, and Homebrew identify the same reviewed v0.9.6 revision.
- Both published macOS executables carry the expected Developer ID team and stable signing
  identifier, validate strictly, and have accepted notarization. Checksums describe their final
  signed bytes, and Homebrew uses the same archives.
- Exact-revision validation and the release workflow pass. A real v0.9.2 standalone updater in an
  ephemeral isolated Linux fixture obtains the published v0.9.6 release successfully.
- This host's installed binary, real jobs/services, unrelated background records, signing keys,
  and existing released tags/assets stay intact.

## Windows 11 support amendment (2026-10-02)

**Historical superseded scope (2026-12-27):** Windows support is deferred. This amendment and subsequent Windows-specific qualification records are preserved as history, not active launch or CI/release requirements.

The next platform milestone adds native Windows 11 x64 and ARM64 per-user operation alongside
the existing macOS/Linux product. This amendment defines planned completion criteria; Windows
is advertised as supported only after the reviewed implementation, native CI, distribution and
clean-machine acceptance pass. Windows Server, x86, system-wide services, MSI/MSIX and Microsoft
Store distribution remain outside this milestone.

- CLI, daemon, dashboard, MCP, process targets, shell targets and HTTP targets share the existing
  durable scheduling, redaction, dry-run, retry, recovery and output contracts on both architectures.
- Default state is machine-local under the current user's LocalAppData. Explicit state overrides
  remain supported. State, tokens, receipts and captured output are private to the owning account;
  unsafe reparse-point traversal is rejected and diagnostics report actual permission facts.
- Direct processes retain explicit argv semantics. Windows shell execution defaults to cmd.exe;
  explicitly selected PowerShell/pwsh and POSIX shells use their documented invocation semantics.
  Batch targets are explicitly shell execution, not silently interpreted direct-process arguments.
- Executable resolution uses the effective configured PATH/PATHEXT and working directory, supports
  spaces and Unicode, and records the selected absolute executable. Windows environment names are
  case-insensitive; ambiguous case-colliding names in one configuration layer are rejected, later
  layers override earlier layers, and reserved LOCRON_* names cannot be overridden in any case.
- Every process attempt belongs to an owned process-tree boundary before it can execute target
  code. Cancellation, timeout, replacement and shutdown confirm the entire tree has stopped before
  reporting a confirmed outcome. Cooperative stopping is bounded when available; hard stopping
  retains the existing quarantine and interrupted-unknown behavior when confirmation fails.
- Daemon and dashboard startup registration uses the current interactive user's login session,
  least privilege and no stored password. The daemon runs while the user is logged in, including
  a locked session; signed-out execution is outside this milestone. Registrations impose no
  arbitrary execution-duration, battery, idle or network-availability stop condition and can be
  installed/refreshed/removed without admin. One activation admits at most four role starts, with
  one-minute waits before the three eligible retries. A known failure before execution or a
  confirmed nonzero role exit may consume that budget. Privacy, infrastructure and unconfirmed
  cleanup failures stop explicitly; a new activation requires operator action or the next logon.
- A Windows installation includes the console command and an internal launcher from the same
  verified release. Automatic startup has no console-window flash; the ordinary console command
  keeps its existing terminal and redirected-output behavior. A missing, mismatched or blocked
  launcher produces an explicit refusal rather than a different startup mechanism.
- Local wake notifications are restricted to the owning account and state instance. IPC failure
  retains periodic durable reconciliation and never becomes a correctness prerequisite.
- The initial distribution uses immutable unsigned x64/ARM64 ZIPs from the canonical HTTPS GitHub
  release, SHA-256 verification, native user-scoped installation, an optional PowerShell frontend
  and WinGet ownership. Code signing is a deferred follow-up and cannot block the first milestone.
  Checksum checks are not
  independent publisher authentication. SmartScreen warnings and policy-blocked configurations
  are documented; installation/update does not automatically disable Windows protections.
- Windows standalone installation and offline removal are available through native commands
  without loading an unsigned PowerShell script or changing execution policy. A fresh installation
  defaults to the current user's ordinary local application location with the daemon enabled;
  dashboard and persistent PATH changes are opt-in. Declining services disables both roles, and
  selecting a dashboard while declining services is an explicit argument error. Owned interrupted
  standalone operations can be recovered by operation UUID before ordinary state discovery.
  The optional script route requires an existing operator policy that permits that script.
  Installing over an existing owned receipt preserves all prior enabled role states. Fresh-only
  service/dashboard choices refuse there with guidance to use the explicit service commands.
  Native fresh installation honors the selected global state-directory option or environment
  override. UUID recovery retains the protected original state selection, refuses a new explicit
  state-directory option and ignores an ambient override. An opt-in PATH change preserves the
  existing raw registry format and never claims ownership of a pre-existing literal entry.
- WinGet's portable channel installs package files and its command alias; it does not automatically
  install services or invoke lifecycle hooks. Users explicitly configure services through the
  package executable. A native maintenance procedure records and quiesces exact owned
  registrations before package upgrade/removal and restores prior enabled states after a verified
  upgrade. The standalone installer and updater never adopt package-owned files. Pending native
  handoffs are distinguishable from confirmed installation, preparation, removal or update.
  Maintenance bounds each normalized package executable and registered location to 4,096 UTF-16
  code units including any supported transport prefix in the actual canonical representation,
  so preparation can reserve recovery capacity before changing tasks or files. An
  oversized new location refuses completion and retains disabled tasks and the protected recovery
  record. This distribution limit does not change runtime or state-path support.
- Standalone updates positively verify ownership, source, digest, version and architecture; safely
  coordinate holders of both installed programs and automatic restarts before replacement;
  preserve rollback, enabled/disabled registration state and durable jobs/history; and report completion
  only after both replacements and the requested automatic startup are confirmed. Remaining unowned
  holders produce an actionable bounded refusal. An uncertain automatic start remains pending;
  a task identifier supplied to a manual process cannot establish automatic startup.
  If task restoration fails after both verified new programs and the receipt are durable, the operation
  remains pending restoration and can be resumed; it cannot report completed or replace a newly
  running image behind reactivated roles.
  Existing-operation restoration starts every originally enabled owned registration, including a
  role that was temporarily stopped. Originally disabled registrations are never started.
  Completion requires confirmed owned role startup; an enabled setting or accepted start request
  alone is insufficient, and an uncertain start remains pending without automatic redispatch.
- Windows install/update/package maintenance accepts recorded normalized local paths of at most
  4,096 UTF-16 units. Longer or unsupported paths and an oversized recovery snapshot refuse before
  stopping services or changing installation state; Unicode and paths beyond 260 characters remain
  supported within that bound. Ordinary job/runtime state access keeps its existing path contract.
- Completion requires the same reviewed revision to pass native x64/ARM64 CI and standard-user
  Windows 11 install/run/update/uninstall acceptance without a Rust/Visual Studio/Git Bash/pwsh
  dependency, including descendants, permissions, reboot/login, stock shells and security policy.

Research must validate safe process-tree, ACL, named-pipe and Task Scheduler adapters under the
existing Rust/MSRV and unsafe-code constraints before these implementation choices are frozen.

## Open Questions

Research resolves the second-feedback questions in FINDINGS §42 and records safe Windows adapter
feasibility in §46. Native compilation, adversarial behavior and clean-account acceptance remain
verification gates rather than assumed support. Implementation choices and their trade-offs are
recorded separately from this product specification.


### Default Windows diagnostic service facts (2026-10-04)

With no explicitly selected service backend, Windows doctor reports available
database, executable resolution and access-token permission facts without a
Unix command or a service-registration provider. Registration and dashboard
listener availability remain unprobed: machine output uses null with an explicit
unprobed marker and human output says the checks are unprobed. A configured
access URL does not establish a live listener. Known Unix and explicitly selected
backend facts retain their boolean values and existing shapes; true permission
and I/O failures still refuse. Diagnostic observation does not enable services,
create an access token or dispatch installation/update. This qualifies a limited
diagnostic behavior and does not advertise completed Windows support.

## Dashboard dry-run input correction (2026-10-05)

Dashboard job creation, job updates and settings accept native JSON boolean dry-run values and the existing nullable/text grammar. A preview of an environment value succeeds for both creation and replacement without changing durable state, revealing the value or waking execution. Explicit false and omitted dry-run retain the existing live behavior. Unsupported input types still refuse, and query flag grammar remains unchanged.

## Dashboard cookie recovery correction (2026-10-05)

Ambiguous or malformed session cookies refuse protected API access and token paste while the public entry page and viewer bundle remain loadable. A valid session with an unusable CSRF cookie receives the existing generic authentication refusal from session status so the dashboard can show its token entry flow. Re-pasting the exact token may recover only a unique readable malformed CSRF cookie when no CSRF echo is supplied; duplicate or unreadable cookies and supplied bad echoes still refuse before body access. Token validation precedes new cookies, and normal bearer, form, header and safe public flows retain their contracts.

## Storage contention and foreground progress amendment (2026-10-16)

Issues #180 and #181 select one consistent contention policy across the CLI, local API,
MCP and daemon. A failed state operation distinguishes temporary writer contention from
locked-resource and other persistence failures. Human and machine diagnostics retain the
existing error categories and CLI exit status 5, and add safe operation/stage, measured
elapsed and wait times, retry count, original numeric primary/extended error codes when
available, and useful recovery guidance. Unknown ownership or durable outcome stays
explicitly unknown. Diagnostics never reveal configured values, command arguments,
request contents or credentials, including at verbose/debug levels.

Concurrent mutations share a bounded wait policy and preserve standalone CLI operation
while the daemon is stopped. Automatic cleanup yields to waiting foreground work and is
bounded by both an action budget and elapsed time, with safe pending work resumed later.
Already-started operating-system I/O cannot be forcibly bounded. Short-lived contention
may recover within one total five-second wait budget; retries never replay an uncertain
commit or external side effect. Locked-resource, I/O, corruption and validation failures
do not become blindly retryable contention. Scheduling uniqueness, atomic capacity and
revision checks, cancellation, crash durability, private-state protections, retention
policy and non-mutating/read-only behavior remain required. Advisory coordination cannot
control external writers or promise strict FIFO fairness. Qualification uses isolated
owned state; production jobs, installed binaries and services are outside this change.

### Atomic schema upgrade publication (2026-10-16)

Opening older supported state publishes all required schema changes atomically.
Before a successful commit, readers retain the previously committed schema and
settings; a failed upgrade leaves that prior state recoverable. Initial defaults
and all supported schema changes become visible together for new state. Existing
configured values and the recorded history of completed upgrades are preserved.
Already-current state is verified without an additional write. The existing total
five-second admission budget, crash durability and uncertain-commit policy apply.

## Windows identity failure and deadline clarification (2026-10-16)

A Windows identity request whose existing deadline has elapsed reports a timeout,
including when its initializer fails concurrently. An on-time initializer refusal,
disconnect or unwind reports its corresponding failure without publishing a verified
identity. Unfinished initialization retains its admission until its owned work and
native resources are disposed; observing a failure must not admit replacement work
early. Qualification distinguishes these failure conditions while retaining the
original product deadlines, privacy boundaries and supported-platform requirements.
CI reliability corrections must preserve these behaviors and report required failures
truthfully.

## Complete owned Windows capture cleanup (2026-10-17)

The remaining hosted Windows cancellation capture control must complete its real
owned-state cleanup within its existing allowance. A successful cancellation and
late cleanup remain distinct observations; late cleanup never changes an expired
result into success. Resolve the demonstrated cleanup cost while preserving actual
process-tree termination, durable cancellation, private-state ownership, independent
capture identities, bounded output, original deadlines and refusal controls.
Qualification must execute the corrected control and complete native platform
matrix on the final source before this residual failure is reported as resolved.

### Windows cancellation qualification phases (2026-10-17)

Qualification measures cancellation after proving that an actual owned process is
running and making progress. Preparing isolated state and reaching that premise
must remain bounded, and failures there remain setup failures. From immediately
before the actual cancellation request, require durable cancellation, confirmed
process termination, stopped progress and complete owned cleanup within eight
seconds. The entire fixture retains its entry-born thirty-second ceiling and the
product retains its default five-second termination grace. An expired phase or
late cleanup cannot become success. This explicitly replaces the Windows fixture's
inherited eight seconds from daemon spawn; it does not promise or demonstrate an
eight-second cold-start-plus-cancellation product guarantee.

### Observe live stream premises before advancing fixtures (2026-10-17)

Live-stream qualification must observe the real preceding stage before advancing
the owned lifecycle. Elapsed time alone cannot prove that a polling observer saw
an intermediate state or output. Preserve the required queued, starting, output,
running and terminal event ordering, exact payloads, reconnect/disconnect behavior
and terminal stream closure. Retain the existing ten-second allowance for each
stream read and the production polling interval; this is not a new global
ten-second test horizon. Missing observations, read failures and premature closure
remain failures.

### Qualify bounded maintenance by real progress (2026-10-17)

An automatic maintenance pass may yield successfully before completing an action.
Qualification of eventual recovery or pruning must follow actual bounded passes
to their required durable result while preserving exact final counts and state.
Qualification of foreground yielding must prove actual intent acquisition before
checking retained output and pending work. Preserve the production action/time
budgets, the existing five-second test progress allowance and immediate refusal
of real errors. Explicit expiry, action-limit and refusal controls remain distinct
observations; eventual progress cannot replace their safety assertions.

### Isolate orphan safety from age-based retention (2026-10-17)

Qualification that unreferenced output is removed while referenced output survives
must keep that referenced run eligible to remain. Synthetic ancient lifecycle
timestamps combined with the real filesystem clock must not accidentally request
age-based removal of the reference. Isolate that fixture's retention setting;
preserve its exact recovery, orphan-removal and file-survival assertions and all
existing progress budgets. Default production retention remains unchanged.

## Qualify recovery after releasing a real reader (2026-10-17)

After an actual held reader causes the required timeout and leaves recovery
pending, release that same reader before qualifying eventual recovery. Follow
real bounded maintenance passes to completion within the existing progress
allowance. Preserve the original held-reader error, elapsed-time, pending-state,
exact recovery count and complete frame assertions. The initial refusal and
post-release completion remain separate observations with unchanged limits.

### Observe other Windows recovery premises (2026-10-17)

A recovery-completion notification must represent actual completed recovery, even
when earlier bounded passes yield. Qualification that mutates a finalized output
must first establish actual finalization. Preserve real-reader no-completion and
receiver limits, exact final payloads, private-state refusal and all existing
product limits. Partial success is neither a completion nor an expected error.

## Require all native Windows results before ordinary PR acceptance (2026-10-17)

Ordinary pull requests must not satisfy their required Windows check unless all
three supported native qualification environments and Windows lint succeed.
Failure, cancellation or skipped native qualification must block acceptance.
When repository-administration writes are unavailable, enforce this through an
existing required CI result without changing repository permissions or weakening
the existing strict checks. Preserve exploratory-dispatch scope, native execution
limits, original test commands and truthful failed results.

## Diagnose an unexpected native fixture target exit safely (2026-10-17)

If a controlled native qualification target ends before its required continuation,
preserve the failed state and original lifecycle assertions. Report only bounded,
closed classifications from that terminated target's finalized output; never
publish raw job output, paths, arguments, tokens or panic text. Preserve all
original deadlines and ownership/cleanup behavior. Capture the actual failure
stage before selecting a corrective behavior. Additional diagnostic repetitions
must be finite, stop at their first failure and never turn a failed observation
into a passing qualification.

### Cover the native target's actual failure observation point

A controlled target's unexpected terminal failure must receive the same closed,
bounded diagnosis whether detected before running, while checking continuation,
or while waiting for completion. Existing assertions, time limits and passing
behavior remain unchanged. Diagnose a progress deadline only after its original
assertion fails; live or unavailable output remains unobserved.

## Preserve native heartbeat publication through bounded access conflicts

A native qualification target must preserve its last complete progress counter
when an observed Windows access conflict temporarily refuses atomic publication.
It may retry only that observed refusal using the same fully written candidate
within a short finite publication allowance. Preserve every outer lifecycle
deadline and required progress observation. Permanent refusal and other errors
remain failures; never replace them with success or create a new counter/file
on each retry. Report at most one closed terminal publication error. This is
fixture behavior, with no change to product process/output handling or security.

## Keep diagnostic controls independent of lifecycle admission

Qualification must retain the original native lifecycle workload and all of its
real admission/deadline assertions. Newly added diagnostic parser/file controls
must run in their own test process so their private-file preparation cannot
consume lifecycle fixtures' shared process admission capacity. Run every control
and preserve each family's default test parallelism, original limits and exact
success/refusal assertions. Process isolation must not skip, retry, extend or
convert any failed case into success.

### Bound independent fixture preparation before lifecycle qualification

Coordinate only independent lifecycle fixture preparation so unrelated fresh
state creation does not compete for one process's bounded preparation service.
Give preparation one entry-born thirty-second horizon including queue waiting,
keep exactly one real store open under its existing five-second policy, and
release preparation ownership before lifecycle work starts. Real errors and
late preparation still fail immediately. Preserve cold/first-run/refusal cases
that intentionally create absent state and every existing lifecycle deadline;
this changes setup scheduling, not product admission or test success criteria.

## PR #198 audit and CI acceptance

Resolve the six RustSec findings reported by Audit for PR #198 using available
patched dependencies, retaining Rust 1.94 support. Clear yanked dependencies
where the compatible graph permits it. Keep the native Windows foundation gates
effective and correct any confirmed failure without weakening their test coverage.
Tagged macOS publication must require successful hosted signing and notarization,
and signing credentials must be cleaned up when signing fails. Current release
instructions must describe the hosted process.


## Supported platform scope (2026-12-27)

The product supports macOS and Linux only. Windows is not an available, qualified or promised distribution platform. Do not build, test, package, sign, publish or advertise Windows as part of ordinary CI or release. Prior source/history and immutable released artifacts remain preserved; no Windows release or support is implied by retained conditional implementation. A future Windows milestone requires an explicit product decision and new native qualification. Current non-Windows behavior, supported architectures, validation and immutable release guarantees remain unchanged.


Ordinary PR/main CI provides fast deterministic and required security checks; relevant high-risk integrations are qualified during development and attached to the exact PR. Full supported-platform qualification and packaging happen only through explicit manual release, on the same exact candidate, with immutable verified artifacts. Changes to this CI policy itself require an ordinary reviewed transition with actual supported-platform proof.
