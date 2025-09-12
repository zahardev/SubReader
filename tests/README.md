# Test Execution Guide

## Test Framework
This project uses Python's built-in `unittest` framework for testing.

## Running Tests

### Prerequisites
- Python 3.8 or higher
- All dependencies installed (`pip install -r requirements.txt`)

### Test Commands

#### Run All Tests
```bash
python3 -m unittest discover tests -v
```

#### Run Specific Test File
```bash
python3 -m unittest tests.test_config -v
python3 -m unittest tests.test_text_handler -v
python3 -m unittest tests.test_gui -v
python3 -m unittest tests.test_navigation -v
```

#### Run Specific Test Method
```bash
python3 -m unittest tests.test_config.TestConfig.test_load_default_config -v
```

### Test Structure
- **test_config.py**: Configuration loading and validation tests
- **test_text_handler.py**: File reading and text processing tests
- **test_gui.py**: GUI component and display tests
- **test_navigation.py**: Navigation logic and hotkey tests

### Test Data
- Test files are located in `tests/data/` directory
- Mock objects are used for GUI testing to avoid requiring display
- Temporary files are created in `tests/temp/` for file operation tests

### TDD Workflow
1. **Write failing test** - Test should fail initially
2. **Run test** - Verify it fails as expected
3. **Implement minimal code** - Just enough to make test pass
4. **Run test again** - Verify it now passes
5. **Refactor if needed** - Improve code while keeping tests green

### Important Notes
- **ALWAYS** use `python3` command, not `python`
- Tests must be run from project root directory
- GUI tests use mock objects to avoid display requirements
- File tests clean up temporary files automatically
