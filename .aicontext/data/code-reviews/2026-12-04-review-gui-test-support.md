# Code Review: GUI test support fix (Config mock, ttk.Style stub, XDG isolation)

Date: 2026-12-04
Scope: uncommitted changes — new `tests/gui_test_support.py`; setUpModule/tearDownModule, `make_config_mock()` and `{**default_config(), ...}` changes in `tests/test_gui.py` and `tests/test_integration.py` (1.3.0 preference tests excluded)

## Summary

| # | Severity | Recommendation | Action | File:Line | Finding |
|---|----------|----------------|--------|-----------|---------|
| 1 | major | fix | — | `tests/test_gui.py:17`, `tests/test_integration.py:19` | `from gui_test_support import ...` breaks the documented single-module run (`python3 -m unittest tests.test_gui -v`) with ModuleNotFoundError |

## Findings

### 1. Single-module test invocation broken by the new support import
- **File:** `tests/test_gui.py:17`, `tests/test_integration.py:19`
- `tests/` has no `__init__.py`, and the test modules only add `src/` to `sys.path`. `discover tests` works because discovery puts `tests/` on `sys.path`, but the commands documented in `README.md:156` and `tests/README.md:21-29` (`python3 -m unittest tests.test_gui -v`, and `tests.test_X.TestClass.test_method`) now fail. Verified: `python3 -m unittest tests.test_gui` -> `ModuleNotFoundError: No module named 'gui_test_support'`. Before this change, that command worked because the module only imported from `src/`. This hurts the usual workflow of running one failing test while debugging.
- **Fix:** In both test modules, add `sys.path.insert(0, str(Path(__file__).parent))` next to the existing `src` insert (before the `gui_test_support` import). You could also make `tests/` a package and use a relative import, but that is a bigger change.
- **Action:** —
- [ ] Add tests dir to sys.path in test_gui.py and test_integration.py

## Positive
- XDG isolation works: `~/.config/subreader/preferences.yaml` mtime did not change after running the full suite. The full suite passes (94 tests, OK).
- `make_config_mock()` returns real default preferences, layout and icon dicts from the project's own `Config`, so the tests follow schema changes instead of hardcoding them. Each call builds new dicts, so GUI changes to `user_preferences` don't carry over between tests.
- `{**default_config(), 'text': ..., 'background': ...}` keeps each test's overrides and fills in the `layout`/`icon` keys that are now required.
- Module-level start/stop via setUpModule/tearDownModule is simple, and stop undoes the patches in LIFO order.

## Decisions
