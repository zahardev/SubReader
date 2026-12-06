"""
GUI components for SubReader using tkinter.
"""
import logging
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
try:
    from .text_handler import TextHandler
    from .config import Config
    from .file_dialog import ask_open_filename
    from .app_logging import FreezeWatchdog, report_tk_callback_exception
except ImportError:
    from text_handler import TextHandler
    from config import Config
    from file_dialog import ask_open_filename
    from app_logging import FreezeWatchdog, report_tk_callback_exception

logger = logging.getLogger(__name__)
GEOMETRY_SAVE_DELAY_MS = 500


# Modern Dark Color Palette (GitHub Dark inspired)
class DarkTheme:
    """Modern dark theme color palette."""
    
    # Background colors
    BACKGROUND_PRIMARY = '#454545'      # Main background
    BACKGROUND_SECONDARY = '#A9A9A9'    # Panel background
    BACKGROUND_FIELDS = '#FFFFFF'    # Field background
    BACKGROUND_BUTTONS = '#585858'     # Button background
    
    # Text colors
    TEXT_PRIMARY = '#305F8F'            # Primary text
    TEXT_FIELDS = '#393A3B'          # Secondary text
    TEXT_BUTTONS = '#f0f6fc'          # Secondary text
    TEXT_SECONDARY = '#8b949e'          # Secondary text
    TEXT_MUTED = '#6e7681'              # Muted text
    
    # Border and accent colors
    BORDER_PRIMARY = '#717171'          # Primary borders
    BORDER_SECONDARY = '#AE1A5C'        # Secondary borders
    ACCENT_PRIMARY = '#238636'          # Primary accent
    ACCENT_SECONDARY = '#0765C3'        # Secondary accent
    
    # Interactive states
    BUTTON_HOVER = '#7A7A7A'            # Button hover state
    BUTTON_ACTIVE = '#525252'           # Button active state
    INPUT_FOCUS = '#0765C3'             # Input focus border
    
    # Shadow colors
    SHADOW_LIGHT = '#B8B8B8'            # Light shadow
    SHADOW_BUTTONS = '#474646'            # Light shadow
    SHADOW_DARK = '#474646'             # Dark shadow


class SubReaderGUI:
    """Main GUI class for SubReader application."""
    
    def __init__(self, root=None, file_path=None):
        """Initialize the GUI application."""
        if root is None:
            self.root = tk.Tk()
        else:
            self.root = root
        
        self.root.report_callback_exception = report_tk_callback_exception
        self.freeze_watchdog = FreezeWatchdog()
        self._geometry_save_job = None
            
        self.root.title("SubReader")
        self.root.configure(bg=DarkTheme.BACKGROUND_PRIMARY)
        
        # File path variable
        self.file_path_var = tk.StringVar(self.root)
        
        # Text handler instance
        self.text_handler = TextHandler()
        
        # Configuration instance
        self.config_manager = Config()
        
        # Load configuration early for layout settings
        self.config_data = self.config_manager.load_config()
        
        # Load user preferences and set window geometry
        self.user_preferences = self.config_manager.load_user_preferences()
        self._set_window_geometry()
        
        # Load last file path from preferences
        self._load_last_file_path_from_preferences()
        
        # Load application icon
        self.load_application_icon()
        
        # Text display variables
        self.text_display_area = None
        self.current_line_index = 0
        self.loaded_lines = []
        
        # Create GUI components
        self.create_widgets()
        
        # Bind window events for geometry persistence
        self._bind_window_events()
        
        # If file_path is provided, load it automatically
        if file_path:
            self.file_path_var.set(file_path)
            # Don't call run_application() here to avoid GUI creation during testing
            # Instead, we'll handle this in the main() function
    
    def load_application_icon(self):
        """Load application icon using configuration settings."""
        try:
            # Get icon settings from already loaded configuration
            icon_settings = self.config_manager.get_icon_settings(self.config_data)
            
            # Get project root directory
            project_root = Path(__file__).parent.parent
            
            # Try primary icon from config
            primary_icon = icon_settings.get('primary', 'favicon_48x48.png')
            primary_path = project_root / "assets" / primary_icon
            if primary_path.exists():
                # Load PNG image for iconphoto
                icon_image = tk.PhotoImage(file=str(primary_path))
                self.root.iconphoto(True, icon_image)
                # Store reference to prevent garbage collection
                self._icon_image = icon_image
                return
            
            # Try fallback icon from config
            fallback_icon = icon_settings.get('fallback', 'favicon6.png')
            fallback_path = project_root / "assets" / fallback_icon
            if fallback_path.exists():
                icon_image = tk.PhotoImage(file=str(fallback_path))
                self.root.iconphoto(True, icon_image)
                self._icon_image = icon_image
                return
                
        except Exception:
            # Continue without icon if loading fails; the app works without it
            logger.warning("Cannot load application icon", exc_info=True)
    
    def create_widgets(self):
        """Create and layout GUI widgets."""
        # Configure root grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)  # Text display area will be in row 1
        
        # Get layout settings for padding
        layout_settings = self.config_manager.get_layout_settings(self.config_data)
        file_frame_padding = layout_settings['file_frame_padding']
        grid_padding = layout_settings['grid_padding']
        
        # File selection frame - fixed height, always visible with modern styling
        file_frame = ttk.LabelFrame(self.root, text="📁 File Selection", padding=str(file_frame_padding))
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(grid_padding, 8), padx=(grid_padding, grid_padding))
        file_frame.columnconfigure(1, weight=1)
        
        # Set fixed height for file selection panel (90 pixels for better spacing)
        file_frame.configure(height=90)
        
        # Apply modern styling to the frame
        self._configure_modern_styles()
        file_frame.configure(style='Modern.TLabelframe')
        
        # File path label
        file_label = ttk.Label(file_frame, text="📄 File:", style='Modern.TLabel')
        file_label.grid(row=0, column=0, sticky=tk.W, padx=(0, 8))
        
        # File path entry
        self.file_path_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, 
                                       width=50, style='Modern.TEntry')
        self.file_path_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 8))
        
        # Browse button
        self.browse_button = ttk.Button(file_frame, text="🔍 Browse", 
                                      command=self.browse_file, style='Modern.TButton')
        self.browse_button.grid(row=0, column=2, padx=(0, 8))
        
        # Run button
        self.run_button = ttk.Button(file_frame, text="▶️ Run", 
                                   command=self.run_application, style='Modern.TButton')
        self.run_button.grid(row=0, column=3, padx=(0, 8))
        
        # Help button
        self.help_button = ttk.Button(file_frame, text="❓ Help", 
                                    command=self.show_help, style='Modern.TButton')
        self.help_button.grid(row=0, column=4, padx=(0, 0))
    
    def _configure_modern_styles(self):
        """Configure modern styling for GUI components using dark theme."""
        style = ttk.Style()
        
        # Use 'clam' theme which supports border colors
        style.theme_use('clam')
        
        # Configure modern frame styling with dark theme
        style.configure('Modern.TLabelframe', 
                       background=DarkTheme.BACKGROUND_SECONDARY,
                       borderwidth=2,
                       relief='raised',
                       bordercolor=DarkTheme.BORDER_PRIMARY,
                       lightcolor=DarkTheme.SHADOW_LIGHT,
                       darkcolor=DarkTheme.SHADOW_DARK)
        style.configure('Modern.TLabelframe.Label',
                       background=DarkTheme.BACKGROUND_SECONDARY,
                       foreground=DarkTheme.TEXT_PRIMARY,
                       font=('Segoe UI', 10, 'bold'))
        
        # Configure modern button styling with dark theme
        style.configure('Modern.TButton',
                       background=DarkTheme.BACKGROUND_BUTTONS,
                       foreground=DarkTheme.TEXT_BUTTONS,
                       borderwidth=1,
                       relief='raised',
                       focuscolor='none',
                       font=('Segoe UI', 9),
                       padding=(12, 6),
                       lightcolor=DarkTheme.SHADOW_DARK,
                       darkcolor=DarkTheme.SHADOW_DARK)
        style.map('Modern.TButton',
                 background=[('active', DarkTheme.BUTTON_HOVER), ('pressed', DarkTheme.BUTTON_ACTIVE)],
                 relief=[('pressed', 'sunken'), ('!pressed', 'raised')],
                 lightcolor=[('pressed', DarkTheme.BACKGROUND_BUTTONS), ('!pressed', DarkTheme.SHADOW_BUTTONS)],
                 darkcolor=[('pressed', DarkTheme.BACKGROUND_BUTTONS), ('!pressed', DarkTheme.SHADOW_BUTTONS)])
        
        # Configure modern entry styling with dark theme
        style.configure('Modern.TEntry',
                       fieldbackground=DarkTheme.BACKGROUND_FIELDS,
                       foreground=DarkTheme.TEXT_FIELDS,
                       borderwidth=1,
                       relief='solid',
                       bordercolor=DarkTheme.BORDER_PRIMARY,
                       font=('Segoe UI', 9),
                       padding=(8, 6))
        style.map('Modern.TEntry',
                 bordercolor=[('focus', DarkTheme.INPUT_FOCUS)])
        
        # Configure modern label styling with dark theme
        style.configure('Modern.TLabel',
                       background=DarkTheme.BACKGROUND_SECONDARY,
                       foreground=DarkTheme.TEXT_PRIMARY,
                       font=('Segoe UI', 9))
        
        # Configure modern frame styling for text display area
        style.configure('Modern.TFrame',
                       background=DarkTheme.BACKGROUND_PRIMARY)
    
    def browse_file(self):
        """Open the native file dialog to select a text file."""
        file_path = ask_open_filename(self._get_dialog_start_dir(), parent=self.root)
        
        if file_path:
            self.file_path_var.set(file_path)
    
    def _get_dialog_start_dir(self):
        """Return the last opened file's folder, or the home folder if it is unavailable."""
        last_file_path = self.user_preferences.get('files', {}).get('last_file_path', '')
        if last_file_path:
            last_folder = Path(last_file_path).expanduser().parent
            if last_folder.is_dir():
                return str(last_folder)
        return str(Path.home())
    
    def run_application(self):
        """Run the application with the selected file."""
        file_path = self.file_path_var.get().strip()
        
        # Validate file path
        if not file_path:
            messagebox.showerror("Error", "Please select a file")
            return
        
        # Check if file exists
        if not Path(file_path).exists():
            messagebox.showerror("Error", f"File not found: {file_path}")
            return
        
        try:
            # Load and validate file
            lines = self.text_handler.load_file(file_path)
            self.loaded_lines = lines
            self.current_line_index = 0
            
            # Save file path to preferences after successful loading
            self._save_file_path_to_preferences(file_path)
            logger.info("Loaded %s (%d lines)", file_path, len(lines))
            
            # Create text display area
            self.create_text_display()
            
            # Bind navigation hotkeys
            self.bind_navigation_hotkeys()
            
            # Display first line
            self.display_current_line()
            
        except (ValueError, FileNotFoundError) as e:
            logger.warning("Cannot load %s: %s", file_path, e)
            messagebox.showerror("Error", str(e))
        except Exception as e:
            logger.exception("Unexpected error loading %s", file_path)
            messagebox.showerror("Error", f"Unexpected error: {str(e)}")
    
    def create_text_display(self):
        """Create the text display area with configuration-based styling."""
        if self.text_display_area is not None:
            # Remove existing display area
            self.text_display_area.destroy()
        
        # Get layout settings for padding
        layout_settings = self.config_manager.get_layout_settings(self.config_data)
        grid_padding = layout_settings['grid_padding']
        
        # Create text display frame
        display_frame = ttk.Frame(self.root)
        display_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(8, grid_padding), padx=(grid_padding, grid_padding))
        
        # Set frame background to match theme
        display_frame.configure(style='Modern.TFrame')
        
        # Configure grid weights for expansion (already done in create_widgets)
        display_frame.rowconfigure(0, weight=1)
        display_frame.columnconfigure(0, weight=1)
        
        # Get layout settings for padding
        layout_settings = self.config_manager.get_layout_settings(self.config_data)
        horizontal_padding = layout_settings['horizontal_padding']
        
        # Create text display widget with configuration
        self.text_display_area = tk.Text(
            display_frame,
            wrap=tk.WORD,  # Word-boundary wrapping
            width=self.config_data['text']['width'],  # Configurable width in characters
            font=(self.config_data['text']['font'], self.config_data['text']['size']),
            fg=self.config_data['text']['color'],
            bg=self.config_data['background']['color'],
            state='disabled',  # Make read-only
            padx=horizontal_padding,  # Configurable horizontal padding
            pady=0   # No vertical padding (we handle this with margin lines)
        )
        
        # Note: Text widget justify is handled during text insertion, not widget configuration
        
        # Calculate and set display height
        height = self.calculate_display_height()
        self.text_display_area.configure(height=height)
        
        # Grid the text display area without padding
        self.text_display_area.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), 
                                   padx=0, pady=0)
    
    def calculate_display_height(self):
        """Calculate display height based on screen size and configuration."""
        # Get screen height
        screen_height = self.root.winfo_screenheight()
        
        # Calculate available height (screen height - window chrome - fixed file selection panel)
        # File selection panel: 90px + padding + window chrome
        available_height = screen_height - 220  # Account for window chrome (130px) + file panel (90px)
        
        # Calculate height based on text size
        text_size = self.config_data['text']['size']
        line_height = text_size + 10  # Add some padding
        
        # Calculate number of lines that fit
        max_lines = max(1, available_height // line_height)
        
        return max_lines
    
    def display_current_line(self):
        """Display the current line in the text display area."""
        if not self.loaded_lines:
            return
        
        if 0 <= self.current_line_index < len(self.loaded_lines):
            current_text = self.loaded_lines[self.current_line_index]
            
            # Enable text widget for editing
            self.text_display_area.configure(state='normal')
            
            # Clear existing content
            self.text_display_area.delete('1.0', tk.END)
            
            # Add top margin and insert text
            self._insert_text_with_margin(current_text)
            
            # Disable text widget to make it read-only
            self.text_display_area.configure(state='disabled')
        else:
            # Enable text widget for editing
            self.text_display_area.configure(state='normal')
            
            # Clear existing content
            self.text_display_area.delete('1.0', tk.END)
            
            # Disable text widget to make it read-only
            self.text_display_area.configure(state='disabled')
    
    def _insert_text_with_margin(self, text):
        """Insert text with configurable top margin. Horizontal padding handled by widget padx setting."""
        # Get layout settings from configuration
        layout_settings = self.config_manager.get_layout_settings(self.config_data)
        top_margin_pixels = layout_settings['top_margin']
        
        # Calculate approximate lines for top margin based on font size
        font_size = self.config_data['text']['size']
        # Rough calculation: top_margin_pixels / (font_size + some spacing)
        top_margin_lines = max(1, top_margin_pixels // (font_size + 5))
        
        # Add top margin lines before the text
        text_with_margin = '\n' * top_margin_lines + text
        
        # Insert the text with top margin (horizontal padding handled by widget padx)
        self.text_display_area.insert('1.0', text_with_margin)
        
        # Apply text alignment using tags
        alignment = self.config_data['text']['alignment']
        if alignment == 'center':
            self.text_display_area.tag_configure('center', justify='center')
            self.text_display_area.tag_add('center', '1.0', tk.END)
        elif alignment == 'right':
            self.text_display_area.tag_configure('right', justify='right')
            self.text_display_area.tag_add('right', '1.0', tk.END)
        # 'left' is default, no tag needed
    
    def _convert_hotkey_to_tkinter(self, hotkey_string):
        """
        Convert hotkey string from config to tkinter key binding format.
        
        Args:
            hotkey_string (str): Hotkey string like "Ctrl+n" or "Ctrl+Shift+n"
        
        Returns:
            str: Tkinter key binding format like "<Control-n>" or "<Control-Shift-N>"
        """
        if not hotkey_string:
            return None
        
        # Convert to lowercase for consistency
        hotkey = hotkey_string.lower()
        
        # Build the tkinter binding string
        modifiers = []
        key = hotkey
        
        # Extract modifiers
        if 'ctrl+' in hotkey:
            modifiers.append('Control')
            key = key.replace('ctrl+', '')
        
        if 'shift+' in key:
            modifiers.append('Shift')
            key = key.replace('shift+', '')
            # For Shift combinations, use uppercase key
            key = key.upper()
        
        if 'alt+' in key:
            modifiers.append('Alt')
            key = key.replace('alt+', '')
        
        # Build the final binding string
        if modifiers:
            modifier_str = '-'.join(modifiers)
            return f'<{modifier_str}-{key}>'
        else:
            return f'<{key}>'
    
    def bind_navigation_hotkeys(self):
        """Bind navigation hotkeys to the root window."""
        if not self.config_data:
            return
        
        # Get hotkey settings from config
        hotkeys = self.config_manager.get_hotkey_settings(self.config_data)
        
        # Convert config hotkeys to tkinter format
        forward_binding = self._convert_hotkey_to_tkinter(hotkeys['forward'])
        backward_binding = self._convert_hotkey_to_tkinter(hotkeys['backward'])
        
        # Bind forward navigation
        if forward_binding:
            self.root.bind(forward_binding, lambda event: self.navigate_forward())
        
        # Bind backward navigation
        if backward_binding:
            self.root.bind(backward_binding, lambda event: self.navigate_backward())
    
    def navigate_forward(self):
        """Navigate to the next line."""
        if not self.loaded_lines:
            return
        
        if not self.is_at_file_end():
            self.current_line_index += 1
            self.display_current_line()
    
    def navigate_backward(self):
        """Navigate to the previous line."""
        if not self.loaded_lines:
            return
        
        if not self.is_at_file_start():
            self.current_line_index -= 1
            self.display_current_line()
    
    def is_at_file_end(self):
        """Check if we're at the end of the file."""
        if not self.loaded_lines:
            return True
        return self.current_line_index >= len(self.loaded_lines) - 1
    
    def is_at_file_start(self):
        """Check if we're at the start of the file."""
        return self.current_line_index <= 0
    
    def show_help(self):
        """Show help dialog with usage instructions."""
        help_text = """SubReader - Text File Reader

USAGE:
1. Click 'Browse...' to select a .txt file
2. Click 'Run' to load and display the file
3. Use navigation hotkeys to read through the text

NAVIGATION:
• Ctrl+N: Move to next line
• Ctrl+Shift+N: Move to previous line

EXITING:
• Ctrl+C: Exit the application gracefully
• Close button: Close the application

FILE REQUIREMENTS:
• Only .txt files are supported
• Files must be UTF-8 encoded
• Maximum file size: 5MB

CONFIGURATION:
• Settings can be modified in config/config.yaml
• Includes background color, text formatting, and hotkeys

For more information, see the documentation in the docs/ folder."""
        
        messagebox.showinfo("SubReader Help", help_text)
    
    def run(self):
        """Start the GUI application."""
        # Set up protocol handler for window closing
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Set up signal handling for Ctrl+C
        import signal
        signal.signal(signal.SIGINT, self.signal_handler)
        
        # Use after() to periodically check for signals
        self.freeze_watchdog.start()
        self.check_signals()
        self.root.mainloop()
    
    def signal_handler(self, sig, frame):
        """Handle Ctrl+C gracefully."""
        print('\nReceived Ctrl+C, exiting gracefully...')
        self.root.quit()
        self.root.destroy()
    
    def check_signals(self):
        """Check for signals periodically."""
        # This method allows signal handling to work with tkinter;
        # each tick also tells the freeze watchdog the UI loop is alive
        self.freeze_watchdog.beat()
        self.root.after(100, self.check_signals)
    
    def on_closing(self):
        """Handle window closing gracefully."""
        # Save final window geometry before closing
        if self._geometry_save_job is not None:
            self.root.after_cancel(self._geometry_save_job)
            self._geometry_save_job = None
        self._save_window_geometry()
        self.freeze_watchdog.stop()
        logger.info("SubReader closed")
        self.root.quit()
        self.root.destroy()
    
    def _set_window_geometry(self):
        """Set window geometry from user preferences or defaults."""
        window_prefs = self.user_preferences['window']
        
        # Check if geometry should be remembered
        if window_prefs.get('remember_geometry', True):
            width = window_prefs.get('last_width', self.config_data['window']['width'])
            height = window_prefs.get('last_height', self.config_data['window']['height'])
            
            # Check if position should be remembered
            if window_prefs.get('remember_position', False):
                x = window_prefs.get('last_x', 100)
                y = window_prefs.get('last_y', 100)
                geometry = f"{width}x{height}+{x}+{y}"
            else:
                geometry = f"{width}x{height}"
        else:
            # Use default geometry from config
            geometry = f"{self.config_data['window']['width']}x{self.config_data['window']['height']}"
        
        self.root.geometry(geometry)
    
    def _bind_window_events(self):
        """Bind window events for geometry persistence."""
        # Bind Configure event to save geometry on resize
        self.root.bind('<Configure>', self.on_window_configure)
    
    def on_window_configure(self, event):
        """Schedule a geometry save once resizing/moving settles."""
        # Only react to the window itself, not child widget resizes
        if event.widget != self.root:
            return
        if self._geometry_save_job is not None:
            self.root.after_cancel(self._geometry_save_job)
        self._geometry_save_job = self.root.after(GEOMETRY_SAVE_DELAY_MS, self._on_geometry_settled)
    
    def _on_geometry_settled(self):
        """Save geometry after the debounce delay."""
        self._geometry_save_job = None
        self._save_window_geometry()
    
    def _save_window_geometry(self):
        """Save current window geometry to user preferences."""
        try:
            # Get current geometry
            geometry = self.root.geometry()
            
            # Parse geometry string (format: "WIDTHxHEIGHT+X+Y" or "WIDTHxHEIGHT")
            if '+' in geometry:
                size_pos = geometry.split('+')
                size = size_pos[0]
                x = int(size_pos[1])
                y = int(size_pos[2])
            else:
                size = geometry
                x = 100  # Default position
                y = 100  # Default position
            
            width, height = map(int, size.split('x'))
            
            # Update user preferences
            self.user_preferences['window']['last_width'] = width
            self.user_preferences['window']['last_height'] = height
            self.user_preferences['window']['last_x'] = x
            self.user_preferences['window']['last_y'] = y
            
            # Save preferences
            self.config_manager.save_user_preferences(self.user_preferences)
            
        except (ValueError, IndexError):
            # Keep previous geometry if the string cannot be parsed
            logger.warning("Cannot parse window geometry", exc_info=True)
    
    def _save_file_path_to_preferences(self, file_path):
        """Save file path to user preferences."""
        try:
            # Update user preferences
            self.user_preferences['files']['last_file_path'] = file_path
            
            # Save preferences
            self.config_manager.save_user_preferences(self.user_preferences)
            
        except Exception:
            # Don't interrupt file loading
            logger.exception("Cannot save last file path")
    
    def _load_last_file_path_from_preferences(self):
        """Load last file path from user preferences and set it in the GUI."""
        try:
            files_prefs = self.user_preferences['files']
            last_file_path = files_prefs.get('last_file_path', '')
            
            if last_file_path:
                # Set the file path in the GUI
                self.file_path_var.set(last_file_path)
                
                # Auto-load the file if enabled
                if files_prefs.get('auto_load_last_file', False):
                    self.run_application()
                    
        except Exception:
            # Don't interrupt GUI initialization
            logger.exception("Cannot restore last file path")
