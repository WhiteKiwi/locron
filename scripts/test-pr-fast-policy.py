"""Pure fixtures: two-tier selection, aggregate result and exact release run."""
import copy
import importlib.util
from pathlib import Path
import unittest


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


policy = module('pr-fast-policy')
release = module('release-ci-gate')


class Selection(unittest.TestCase):
    def test_conservative_classification(self):
        code = {'linux', 'windows', 'frontend'}
        for paths, expected in [
            (['docs/guide.md'], {'docs'}),
            (['docs/RELEASE.md'], code | {'msrv'}),
            (['docs/planning/PR_FAST_CI_2026-12-27.md'], code | {'msrv'}),
            (['packaging/unknown'], code | {'msrv'}),
            (['crates/locron-server/frontend/src/router.ts'], {'frontend'}),
            (['crates/locron-server/frontend/dist/new.js'], {'frontend'}),
            (['crates/locron-core/src/lib.rs'], code),
            (['docs/guide.md', 'crates/locron-server/frontend/src/router.ts'], code),
            (['crates/locron-core/src/lib.rs', 'crates/locron-server/frontend/src/router.ts'], code),
            (['Cargo.lock'], code | {'msrv'}),
            (['crates/locron-server/frontend/pnpm-lock.yaml'], code | {'msrv'}),
            (['.github/workflows/ci.yml'], code | {'msrv'}),
            (['scripts/unknown.py'], code | {'msrv'}),
            (['docs/unknown.bin'], code | {'msrv'}),
            ([], code | {'msrv'}),
        ]:
            with self.subTest(paths=paths):
                self.assertEqual(policy.classify(paths), expected)

    def test_required_check_rejects_selected_skip_and_unexpected_results(self):
        selection = dict.fromkeys(policy.CHECKS, 'false') | {'docs': 'true'}
        results = dict.fromkeys(policy.CHECKS, 'skipped') | {'docs': 'success'}
        policy.validate(selection, results)
        for bad in ('failure', 'skipped', 'cancelled'):
            with self.assertRaises(ValueError):
                policy.validate(selection, results | {'docs': bad})
        with self.assertRaises(ValueError):
            policy.validate(selection, results | {'windows': 'success'})
        with self.assertRaises(ValueError):
            policy.validate(selection, {'docs': 'success'})
        with self.assertRaises(ValueError):
            policy.validate(dict.fromkeys(policy.CHECKS, 'false'), dict.fromkeys(policy.CHECKS, 'skipped'))


    def test_required_caller_fast_only_and_high_risk_full(self):
        for paths in (['docs/guide.md'], ['crates/locron-core/src/lib.rs'], ['.github/workflows/ci.yml']):
            selected = policy.classify(paths)
            full = 'msrv' in selected
            selection = {name: str(name in selected).lower() for name in policy.CHECKS} | {'full': str(full).lower()}
            results = {name: 'success' if full else 'skipped' for name in policy.FULL_JOBS}
            results |= dict.fromkeys(policy.EXPLORATORY, 'skipped') | {'scope': 'success', 'fast': 'success'}
            policy.validate_required(selection, results)
            for name in ('scope', 'fast', *policy.FULL_JOBS, *policy.EXPLORATORY):
                for bad in ('failure', 'cancelled', 'success', 'skipped'):
                    if results[name] != bad:
                        with self.subTest(paths=paths, name=name, bad=bad), self.assertRaises(ValueError):
                            policy.validate_required(selection, results | {name: bad})
            with self.assertRaises(ValueError):
                policy.validate_required(selection | {'full': str(not full).lower()}, results)
            with self.assertRaises(ValueError):
                policy.validate_required(selection, {name: result for name, result in results.items() if name != 'fast'})
            with self.assertRaises(ValueError):
                policy.validate_required(selection, results | {'unknown': 'success'})


class Release(unittest.TestCase):
    def setUp(self):
        self.sha = 'a' * 40
        self.run = dict(id=7, run_attempt=2, path='.github/workflows/ci.yml', head_sha=self.sha,
                        head_branch='main', event='push', status='completed', conclusion='success')
        self.jobs = {'jobs': [dict(name=name, head_sha=self.sha, run_id=7, run_attempt=2,
                                   status='completed', conclusion='success' if name in release.SUCCESS else 'skipped')
                              for name in sorted(release.SUCCESS | release.SKIPPED)]}
        self.jobs['total_count'] = len(self.jobs['jobs'])

    def test_complete_exact_run(self):
        release.validate(self.sha, self.run, self.jobs)

    def test_reject_wrong_or_failed_run(self):
        for key, value in [('head_sha', 'b'*40), ('head_branch', 'other'), ('event', 'pull_request'),
                           ('status', 'queued'), ('conclusion', 'failure'), ('run_attempt', 1),
                           ('path', '.github/workflows/pr-fast.yml'), ('id', 8)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                release.validate(self.sha, self.run | {key: value}, self.jobs)

    def test_reject_missing_duplicate_failed_or_stale_job(self):
        for action in ('missing', 'duplicate', 'failed', 'stale', 'wrong-sha', 'unexpected-skip', 'unknown'):
            jobs = copy.deepcopy(self.jobs)
            rows = jobs['jobs']
            row = next(r for r in rows if r['name'] in release.SUCCESS)
            if action == 'missing':
                rows.pop()
            elif action == 'duplicate':
                rows[-1] = copy.deepcopy(rows[0])
            elif action == 'failed':
                row['conclusion'] = 'failure'
            elif action == 'stale':
                row['run_attempt'] = 1
            elif action == 'wrong-sha':
                row['head_sha'] = 'b'*40
            elif action == 'unexpected-skip':
                row['conclusion'] = 'skipped'
            else:
                row['name'] = 'unknown job'
            with self.subTest(action=action), self.assertRaises(ValueError):
                release.validate(self.sha, self.run, jobs)


if __name__ == '__main__':
    unittest.main()
