#!/usr/bin/env python3
"""Fail closed on the exact reusable full Unix qualification inventory."""
import argparse
import json

FULL_JOBS = frozenset({'frontend', 'test', 'lint', 'installer', 'source-package'})


def validate(results):
    if set(results) != FULL_JOBS:
        raise ValueError('unexpected full qualification inventory')
    for name, row in results.items():
        if not isinstance(row, dict) or row.get('result') != 'success':
            raise ValueError(f'full qualification did not succeed: {name}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('results')
    args = parser.parse_args()
    validate(json.loads(args.results))
    print('All same-candidate full Unix qualification jobs succeeded.')


if __name__ == '__main__':
    main()
