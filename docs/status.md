# SubReader

## Project Overview
A Linux GUI text reader application with file selection interface that displays text files line by line with configurable background and text styling. Users can browse and select text files via a file dialog, then navigate through the text using hotkeys with immediate screen updates.

### Requirements
- **File Selection Interface**: Browse button with file dialog to select .txt files
- **File Validation**: Validate file type, size, and encoding before display
- **Text Display**: Display one line of text at a time from .txt files
- **Configurable Appearance**: Solid color background (default: black) and text formatting
- **Dynamic Layout**: Line height adjustment based on screen size
- **Navigation**: Hotkey-based line-by-line navigation (Ctrl+N forward, Ctrl+Shift+N backward)
- **File Limits**: Support for files up to 5MB with UTF-8 encoding only
- **Platform**: Linux platform only

## Main Features
- **File Selection GUI**: Visual file browser with validation
- **Text Display**: Single line display with dynamic screen adaptation
- **Navigation**: Hotkey-based line-by-line navigation
- **Configuration**: Customizable appearance settings via YAML config
- **File Handling**: Plain text file support with comprehensive validation

### Usage examples
```bash
# Launch SubReader GUI application
python3 -m src.main

# The application will open with:
# 1. File selection interface (Browse button + file dialog)
# 2. Run button to validate and display text
# 3. Text display area with navigation controls
```

### Documentation
- Configuration file format and options
- Hotkey customization guide
- File format requirements

### Implementation instructions
- Find a subtask in the `docs/versions/[x.x.x].md` file
- Assess subtask complexity:
  - **Simple subtask:** Implement directly
  - **Complex subtask:** Create a todo list

### Code versioning
Each new task means a new version of the program. Please increment the version yourself if it is not specified. Version x.x.x is calculated incrementally using current version - if this is a feature, update second x, if this is a bug or minor improvement, update third x.

Example:
Current version: 1.2.0
If asking to fix a bug: planned version is 1.2.1
If asking for a new feature: planned version is 1.3.0.

### Feature Implementation
When asking for a feature or a bug fix, you must:  

1. Create the task plan in `/docs/versions/x.x.x.md` using the @generate.mdc rule:
2. Add the link to the version file in the `/docs/status.md` file.

### Important
Your goal is to create a practical, implementable plan with comprehensive documentation that a development team can follow to successfully build the product. All documentation should be interconnected and support the overall implementation strategy.
Please use @guidelines.mdc for best practices.

## Progress
- [ ] [Version 1.0.0] - IN PROGRESS ⏳ | See /docs/versions/1.0.0.md

---

Last Updated: September 12, 2025
