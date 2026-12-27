"""Pure fixtures: two-tier selection, aggregate result and exact release run."""
import copy
import importlib.util
from pathlib import Path
import re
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
        code = {'linux', 'frontend'}
        for paths, expected in [
            (['docs/guide.md'], {'docs'}),
            (['docs/RELEASE.md'], code | {'docs', 'msrv'}),
            (['docs/planning/PR_FAST_CI_2026-12-27.md'], code | {'docs', 'msrv'}),
            (['packaging/unknown'], code | {'docs', 'msrv'}),
            (['crates/locron-server/frontend/src/router.ts'], {'frontend'}),
            (['crates/locron-server/frontend/dist/new.js'], {'frontend'}),
            (['crates/locron-core/src/lib.rs'], code),
            (['docs/guide.md', 'crates/locron-server/frontend/src/router.ts'], code),
            (['crates/locron-core/src/lib.rs', 'crates/locron-server/frontend/src/router.ts'], code),
            (['Cargo.lock'], code | {'docs', 'msrv'}),
            (['crates/locron-server/frontend/pnpm-lock.yaml'], code | {'docs', 'msrv'}),
            (['.github/workflows/ci.yml'], code | {'docs', 'msrv'}),
            (['scripts/unknown.py'], code | {'docs', 'msrv'}),
            (['docs/unknown.bin'], code | {'docs', 'msrv'}),
            ([], code | {'docs', 'msrv'}),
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


    def test_required_caller_validates_exact_selection_and_scope(self):
        for paths in (['docs/guide.md'], ['crates/locron-core/src/lib.rs'], ['.github/workflows/ci.yml']):
            selected = policy.classify(paths)
            selection = {name: str(name in selected).lower() for name in policy.CHECKS}
            results = {'scope': 'success', 'fast': 'success', 'full-qualification': 'skipped'}
            policy.validate_required(selection, results)
            for name in results:
                for bad in ('failure', 'cancelled', 'skipped', 'success'):
                    if bad == results[name]:
                        continue
                    with self.subTest(paths=paths, name=name, bad=bad), self.assertRaises(ValueError):
                        policy.validate_required(selection, results | {name: bad})
            for missing in results:
                with self.assertRaises(ValueError):
                    policy.validate_required(selection, {k:v for k,v in results.items() if k != missing})
            with self.assertRaises(ValueError):
                policy.validate_required(selection, results | {'unknown': 'success'})
            with self.assertRaises(ValueError):
                policy.validate_required(selection | {'full': 'true'}, results)


class Release(unittest.TestCase):
    def test_exact_same_run_full_inventory(self):
        results = {name: {'result': 'success', 'outputs': {}} for name in release.FULL_JOBS}
        release.validate(results)
        for name in results:
            for failure in ('failure', 'skipped', 'cancelled'):
                with self.assertRaises(ValueError):
                    release.validate(results | {name: {'result': failure}})
            with self.assertRaises(ValueError):
                release.validate({k:v for k,v in results.items() if k != name})
        with self.assertRaises(ValueError):
            release.validate(results | {'fast': {'result': 'success'}})
        with self.assertRaises(ValueError):
            release.validate({'fast': {'result': 'success'}})

    def test_full_workflow_retains_unix_matrix_and_ordinary_dispatch_boundary(self):
        workflows = Path(__file__).resolve().parent.parent / '.github/workflows'
        full = (workflows / 'full-ci.yml').read_text()
        test = full.split('  test:\n', 1)[1].split('  lint:\n', 1)[0]
        platforms = re.findall(r'- rust: ([^\n]+)\n\s+runner:\n\s+platform: ([^\n]+)\n\s+os: ([^\n]+)', test)
        self.assertEqual(set(platforms), {
            ('stable', 'linux-x86_64', 'ubuntu-24.04'),
            ('stable', 'linux-aarch64', 'ubuntu-24.04-arm'),
            ('stable', 'macos-x86_64', 'macos-15-intel'),
            ('stable', 'macos-aarch64', 'macos-15'),
            ('1.94.0', 'linux-x86_64', 'ubuntu-24.04'),
        })
        self.assertEqual(len(platforms), 5)
        lint = full.split('  lint:\n', 1)[1].split('  installer:\n', 1)[0]
        self.assertEqual(re.findall(r'platform: ([^\n]+)', lint), ['linux-x86_64', 'macos-aarch64'])
        self.assertNotRegex(full, r'(?m)^\s*(?:runs-on|os):\s+windows')
        self.assertIn('needs: [frontend, test, lint, installer, source-package]', full)
        caller = (workflows / 'ci.yml').read_text()
        self.assertIn("if: github.event_name == 'workflow_dispatch'", caller)
        self.assertIn('needs: [scope, fast, full-qualification]', caller)
        self.assertIn('uses: ./.github/workflows/full-ci.yml', caller)
        self.assertNotIn('windows', caller.lower())


if __name__ == '__main__':
    unittest.main()
