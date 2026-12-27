"""Classify an exact PR merge-tree diff and enforce its selected check inventory."""
import argparse
import json
from pathlib import PurePosixPath

FRONT = 'crates/locron-server/frontend/'
CHECKS = ('docs', 'frontend', 'linux', 'msrv')
POLICY_DOCS = {'docs/RELEASE.md', 'docs/planning/PR_FAST_CI_2026-12-27.md', 'docs/planning/DEFER_WINDOWS_SUPPORT_2026-12-27.md'}


def classify(paths):
    paths = tuple(paths)
    def docs(path):
        return path.startswith('docs/') and path.endswith('.md') and path not in POLICY_DOCS
    def frontend(path):
        tail = path.removeprefix(FRONT)
        return path.startswith(FRONT) and (tail.startswith(('src/', 'public/', 'dist/')) or tail == 'index.html')
    def rust(path):
        parts = PurePosixPath(path).parts
        return (len(parts) >= 4 and parts[0] == 'crates' and parts[1] in {
            'locron-core', 'locron-store', 'locron-engine', 'locron-server', 'locron-cli'
        } and parts[2] in {'src', 'tests'} and path.endswith('.rs'))
    if paths and all(map(docs, paths)):
        return {'docs'}
    if paths and all(map(frontend, paths)):
        return {'frontend'}
    selected = {'linux', 'frontend'}
    if not paths or not all(docs(p) or frontend(p) or rust(p) for p in paths):
        selected.update(('docs', 'msrv'))
    return selected


def validate_required(selection, results):
    if set(selection) != set(CHECKS) or set(results) != {'scope', 'fast', 'full-qualification'}:
        raise ValueError('unexpected caller check inventory')
    if any(value not in ('true', 'false') for value in selection.values()) or 'true' not in selection.values():
        raise ValueError('invalid caller selection')
    if results['scope'] != 'success' or results['fast'] != 'success' or results['full-qualification'] != 'skipped':
        raise ValueError('required classification or fast workflow failed')


def validate(selection, results):
    if set(selection) != set(CHECKS) or set(results) != set(CHECKS):
        raise ValueError('unexpected fast check inventory')
    if any(v not in ('true', 'false') for v in selection.values()) or 'true' not in selection.values():
        raise ValueError('invalid selected check inventory')
    for name in CHECKS:
        if results[name] != ('success' if selection[name] == 'true' else 'skipped'):
            raise ValueError(f'Unexpected result for {name}')


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='command', required=True)
    classify_cmd = sub.add_parser('classify')
    classify_cmd.add_argument('paths')
    verify = sub.add_parser('verify')
    verify.add_argument('selection')
    verify.add_argument('results')
    required = sub.add_parser('verify-required')
    required.add_argument('selection')
    required.add_argument('results')
    args = parser.parse_args()
    if args.command == 'classify':
        with open(args.paths, 'rb') as file:
            raw = file.read()
        selected = classify([p.decode('utf-8', errors='surrogateescape') for p in raw.split(b'\0') if p])
        for name in CHECKS:
            print(f'{name}={str(name in selected).lower()}')
    elif args.command == 'verify-required':
        validate_required(json.loads(args.selection), json.loads(args.results))
        print('Required selected fast CI succeeded.')
    else:
        validate(json.loads(args.selection), json.loads(args.results))
        print('All selected PR fast checks passed; other checks were not selected.')


if __name__ == '__main__':
    main()
