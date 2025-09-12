# Project Structure

## Root Directory
```
SubReader/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── text_handler.py
│   ├── gui.py
│   └── navigation.py
├── tests/
│   ├── __init__.py
│   ├── test_text_handler.py
│   ├── test_gui.py
│   ├── test_navigation.py
│   └── test_config.py
├── config/
│   └── config.yaml
├── docs/
│   ├── versions/
│   ├── status.md
│   ├── bugs.md
│   └── structure.md
├── requirements.txt
├── README.md
└── setup.py
```

## Detailed Structure

### Source Code (`src/`)
- **main.py**: Application entry point and GUI application startup
- **config.py**: Configuration management and validation
- **text_handler.py**: File reading, parsing, and text processing
- **gui.py**: Tkinter GUI components with file selection interface and display logic
- **navigation.py**: Hotkey handling and line navigation logic

### Tests (`tests/`)
- **test_structure.py**: Tests for project structure and basic imports
- **test_text_handler.py**: Tests for file operations and text processing
- **test_gui.py**: Tests for GUI components, file selection interface, and display functionality
- **test_navigation.py**: Tests for navigation logic and hotkey handling
- **test_config.py**: Tests for configuration management

### Configuration (`config/`)
- **config.yaml**: Default application settings including:
  - Background color (default: black)
  - Text formatting (font, size, color, alignment)
  - Window settings
  - Hotkey mappings

### Documentation (`docs/`)
- **versions/**: Version-specific implementation plans
- **status.md**: Project status and progress tracking
- **bugs.md**: Known issues and solutions
- **structure.md**: This file - project organization guide

## File Organization Patterns

### Module Structure
- Each module has a single responsibility
- Clear separation between GUI, business logic, and configuration
- Consistent naming conventions (snake_case for files, PascalCase for classes)

### Configuration Management
- YAML-based configuration files with comments support
- Environment-specific overrides supported
- Validation of configuration values on startup

### Error Handling
- Centralized error handling in GUI components
- Specific error types for different failure modes
- User-friendly error messages via messagebox dialogs
- File validation with clear error feedback

### Testing Strategy
- Unit tests for each module
- Integration tests for complete workflows
- Mock objects for GUI testing
- Test data in dedicated test files
