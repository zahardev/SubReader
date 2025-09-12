# SubReader

A Linux GUI text reader application with file selection interface that displays text files line by line with configurable background and text styling.

## Features

- **File Selection GUI**: Browse and select .txt files via file dialog
- **File Validation**: Comprehensive validation for file type, size, and encoding
- **Text Display**: Single line display with dynamic screen adaptation
- **Navigation**: Hotkey-based line-by-line navigation
- **Configuration**: Customizable appearance settings via YAML config
- **File Handling**: Plain text file support with 5MB size limit

## Requirements

- Python 3.8 or higher
- Linux platform
- tkinter (usually included with Python)
- PyYAML

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd SubReader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Launch the GUI application:
```bash
python3 -m src.main
```

### Application Workflow

1. **File Selection**: Click "Browse..." to select a .txt file
2. **File Validation**: Click "Run" to validate the file
3. **Text Display**: View text line by line with navigation controls

### Navigation Controls

- **Ctrl+N**: Move to next line
- **Ctrl+Shift+N**: Move to previous line

## Configuration

The application uses `config/config.yaml` for settings:

```yaml
# Background settings
background:
  color: "#000000"  # Default black background

# Text formatting settings
text:
  font: "Arial"
  size: 24
  color: "#FFFFFF"  # White text
  alignment: "center"

# Window settings
window:
  width: 800
  height: 600
  fullscreen: false

# Navigation hotkeys
hotkeys:
  forward: "Ctrl+n"
  backward: "Ctrl+Shift+n"
```

## File Requirements

- **File Type**: Only .txt files are supported
- **Encoding**: UTF-8 encoding required
- **Size Limit**: Maximum 5MB file size

## Development

### Running Tests

```bash
# Run all tests
python3 -m unittest discover tests -v

# Run specific test file
python3 -m unittest tests.test_gui -v
```

### Project Structure

```
SubReader/
├── src/                    # Source code
├── tests/                  # Test files
├── config/                 # Configuration files
├── docs/                   # Documentation
└── requirements.txt        # Dependencies
```

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]
