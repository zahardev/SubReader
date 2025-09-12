# Known Issues and Solutions

## Bug Tracking

### Format
For each bug, document:
- **Issue**: Brief description of the problem
- **Root Cause**: Technical explanation of why it occurs
- **Resolution**: Step-by-step solution
- **Prevention**: How to avoid this issue in the future
- **Date**: When the issue was discovered and resolved

---

## Current Issues
*No known issues at project start*

---

## Resolved Issues

### Relative Path Handling Bug (Fixed: September 12, 2025)

**Issue**: The `subreader` command was not handling relative file paths correctly. When running `subreader test.txt` from any directory, it would look for the file relative to the SubReader project directory instead of the current working directory.

**Root Cause**: The `subreader` script was changing the working directory to the project directory (`os.chdir(script_dir)`) before validating file paths, causing relative paths to be resolved from the wrong location.

**Resolution**: 
1. Store the original working directory before changing to project directory
2. For relative paths, temporarily change back to original directory during path validation
3. Change back to project directory after validation

**Prevention**: Always preserve the original working directory when the application needs to change directories for internal operations.

**Date**: September 12, 2025

### Hotkey Configuration Not Working (Fixed: September 12, 2025)

**Issue**: Changing hotkey settings in config.yaml had no effect on the application. The hotkeys were hardcoded and ignored the configuration values.

**Root Cause**: The `bind_navigation_hotkeys()` method in `src/gui.py` was reading the config values but not using them. The actual key bindings were hardcoded as `<Control-n>` and `<Control-Shift-N>`, ignoring the config values. Additionally, the hotkey conversion function didn't handle case sensitivity correctly for Shift combinations.

**Resolution**: 
1. Created `_convert_hotkey_to_tkinter()` method to convert config hotkey strings to tkinter binding format
2. Updated `bind_navigation_hotkeys()` to use the converted config values instead of hardcoded bindings
3. Fixed case sensitivity issue: Shift combinations now use uppercase keys (e.g., `<Shift-N>` instead of `<Shift-n>`)
4. Updated config.yaml to use proper format with Ctrl modifiers

**Prevention**: Always use configuration values instead of hardcoded values. Test hotkey functionality with different config values to ensure they work correctly.

**Date**: September 12, 2025

---

## Common Issues to Watch For

### File Handling
- **File selection validation**: Ensure file dialog only shows .txt files
- **Large file performance**: Monitor memory usage with files approaching 5MB limit
- **Encoding issues**: Ensure UTF-8 validation catches all non-UTF-8 files
- **File permission errors**: Handle cases where files cannot be read
- **File path display**: Verify file path is correctly shown in entry field

### GUI Performance
- **File dialog responsiveness**: Ensure file selection dialog opens quickly
- **Screen update delays**: Ensure hotkey responses are immediate
- **Text rendering**: Monitor performance with very long lines
- **Window resizing**: Ensure text re-centers properly on window resize
- **Component layout**: Verify proper spacing and alignment of GUI elements

### Navigation
- **Hotkey conflicts**: Check for system-level hotkey conflicts
- **Boundary conditions**: Test navigation at file start/end
- **Memory leaks**: Monitor for memory issues during long navigation sessions

### Configuration
- **Invalid config values**: Validate all configuration parameters
- **Missing config files**: Handle graceful fallback to defaults
- **Config file corruption**: Provide recovery mechanisms
