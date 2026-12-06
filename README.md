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
- Optional: `zenity` (or `kdialog`) for the native file dialog; without them SubReader uses Tk's built-in dialog

## Installation

### Quick Installation (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd SubReader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Make SubReader globally available:
```bash
./install.sh
```

4. Reload your shell or run:
```bash
source ~/.bashrc
```

5. Now you can run SubReader from anywhere with:
```bash
subreader
```

### Alternative Installation Methods

#### Method 1: Manual Installation
```bash
# Copy the subreader script to your PATH
cp subreader ~/bin/
chmod +x ~/bin/subreader

# Add ~/bin to your PATH if not already there
echo 'export PATH="$HOME/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

#### Method 2: Python Package Installation (Advanced)
```bash
# Install in development mode (requires proper Python environment)
python3 -m pip install -e . --break-system-packages
```

### Uninstallation

To remove SubReader from your system:
```bash
./uninstall.sh
```

## Usage

Launch the GUI application using one of these methods:

### Method 1: Global command (After installation)
```bash
subreader
```

### Method 2: Direct launcher script
```bash
python3 run_subreader.py
```

### Method 3: Module execution
```bash
python3 -m src.main
```

### Method 4: From src directory
```bash
cd src
python3 main.py
```

### Application Workflow

1. **File Selection**: Click "Browse..." to select a .txt file. The native dialog opens in the folder of the last opened file
2. **File Validation**: Click "Run" to validate the file
3. **Text Display**: View text line by line with navigation controls

### Navigation Controls

- **J**: Move to next line
- **K**: Move to previous line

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
  forward: "j"
  backward: "k"
```

## Logs and Troubleshooting

SubReader writes a log to `~/.local/state/subreader/subreader.log` (or `$XDG_STATE_HOME/subreader/`). It rotates at about 1 MB and keeps 3 old files. Native crashes go to `crash.log` in the same folder.

If the window stops responding for more than 5 seconds, the stack trace of every thread is written to the log. When reporting a freeze or crash, attach `subreader.log` (and `crash.log` if it is not empty).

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
