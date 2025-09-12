# SubReader

## Project Overview
A Linux GUI text reader application that displays text files line by line with configurable background and text styling. Users can navigate through the text using hotkeys with immediate screen updates.

### Requirements
- Display one line of text at a time from .txt files
- Configurable solid color background (default: black)
- Configurable text formatting (font, size, color, alignment)
- Dynamic line height adjustment based on screen size
- Navigation with Ctrl+N (forward) and Ctrl+Shift+N (backward)
- Support for files up to 5MB
- UTF-8 encoding only
- Linux platform only

## Main Features
- **Text Display**: Single line display with dynamic screen adaptation
- **Navigation**: Hotkey-based line-by-line navigation
- **Configuration**: Customizable appearance settings
- **File Handling**: Plain text file support with size limits

### Usage examples
```bash
# Launch SubReader with a text file
python3 subreader.py /path/to/file.txt

# Launch with custom config
python3 subreader.py /path/to/file.txt --config custom_config.json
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
