"""Verify the exact successful full-main CI run before release artifact work."""
import argparse
import json
import re

SUCCESS = frozenset({
    'Dashboard frontend / Node 24.21.0',
    'Lint / linux-x86_64 / Rust 1.98.0', 'Lint / macos-aarch64 / Rust 1.98.0',
    'Windows foundation / aarch64-pc-windows-msvc / Rust stable',
    'Windows foundation / x86_64-pc-windows-msvc / Rust stable',
    'Windows foundation / x86_64-pc-windows-msvc / Rust 1.94.0',
    'Windows lint foundation / Rust 1.98.0',
    'Windows package / x86_64-pc-windows-msvc', 'Windows package / aarch64-pc-windows-msvc',
    'Windows paired package coherence', 'Installer / ubuntu-latest', 'Source packages / Rust 1.94.0',
    'linux-x86_64 / Rust stable', 'linux-x86_64 / Rust 1.94.0', 'linux-aarch64 / Rust stable',
    'macos-x86_64 / Rust stable', 'macos-aarch64 / Rust stable',
})
SKIPPED = frozenset({
    'Classify exact merged PR tree', 'PR fast checks', 'PR fast required',
    'Windows exploratory Clippy / ${{ matrix.platform }} / Rust 1.98.0',
    'Windows exploratory tests / ${{ matrix.platform }} / Rust ${{ matrix.rust }}',
})


def validate(sha, run, jobs):
    if not re.fullmatch('[a-f0-9]{40}', sha):
        raise ValueError('expected full source commit')
    if (run.get('head_sha'), run.get('head_branch'), run.get('event'), run.get('status'), run.get('conclusion'), run.get('path')) != (
            sha, 'main', 'push', 'completed', 'success', '.github/workflows/ci.yml'):
        raise ValueError('latest full main CI run not successful for this source')
    attempt = run.get('run_attempt')
    run_id = run.get('id')
    if type(attempt) is not int or attempt < 1 or type(run_id) is not int or run_id < 1:
        raise ValueError('invalid run attempt identity')
    rows = jobs.get('jobs', [])
    if jobs.get('total_count') != len(rows) or len(rows) != len(SUCCESS | SKIPPED):
        raise ValueError('incomplete or unexpected full CI job inventory')
    names = [row.get('name') for row in rows]
    if len(set(names)) != len(names) or set(names) != SUCCESS | SKIPPED:
        raise ValueError('unexpected full CI job names')
    for row in rows:
        expected = 'success' if row['name'] in SUCCESS else 'skipped'
        if (row.get('run_id'), row.get('run_attempt'), row.get('head_sha'), row.get('status'), row.get('conclusion')) != (
                run_id, attempt, sha, 'completed', expected):
            raise ValueError('unexpected or incomplete full CI job result')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('sha')
    parser.add_argument('run')
    parser.add_argument('jobs')
    args = parser.parse_args()
    with open(args.run) as file:
        run = json.load(file)
    with open(args.jobs) as file:
        jobs = json.load(file)
    validate(args.sha, run, jobs)
    print(f"Full main CI accepted: {run['id']} attempt {run['run_attempt']} on {args.sha}")


if __name__ == '__main__':
    main()
