"""
GUI components for SubReader using tkinter.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
try:
    from .text_handler import TextHandler
    from .config import Config
except ImportError:
    from text_handler import TextHandler
    from config import Config


class SubReaderGUI:
    """Main GUI class for SubReader application."""
    
    def __init__(self, root=None, file_path=None):
        """Initialize the GUI application."""
        if root is None:
            self.root = tk.Tk()
        else:
            self.root = root
            
        self.root.title("SubReader")
        self.root.geometry("600x400")
        
        # File path variable
        self.file_path_var = tk.StringVar(self.root)
        
        # Text handler instance
        self.text_handler = TextHandler()
        
        # Configuration instance
        self.config_manager = Config()
        self.config_data = None
        
        # Text display variables
        self.text_display_area = None
        self.current_line_index = 0
        self.loaded_lines = []
        
        # Create GUI components
        self.create_widgets()
        
        # If file_path is provided, load it automatically
        if file_path:
            self.file_path_var.set(file_path)
            # Don't call run_application() here to avoid GUI creation during testing
            # Instead, we'll handle this in the main() function
    
    def create_widgets(self):
        """Create and layout GUI widgets."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # File selection frame
        file_frame = ttk.LabelFrame(main_frame, text="File Selection", padding="5")
        file_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        # File path label
        ttk.Label(file_frame, text="File:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        
        # File path entry
        self.file_path_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, width=50)
        self.file_path_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 5))
        
        # Browse button
        self.browse_button = ttk.Button(file_frame, text="Browse...", command=self.browse_file)
        self.browse_button.grid(row=0, column=2, padx=(0, 5))
        
        # Run button
        self.run_button = ttk.Button(file_frame, text="Run", command=self.run_application)
        self.run_button.grid(row=0, column=3, padx=(5, 0))
        
        # Help button
        self.help_button = ttk.Button(file_frame, text="Help", command=self.show_help)
        self.help_button.grid(row=0, column=4, padx=(5, 0))
    
    def browse_file(self):
        """Open file dialog to select a text file."""
        file_path = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            self.file_path_var.set(file_path)
    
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
            # Load configuration
            self.config_data = self.config_manager.load_config()
            
            # Load and validate file
            lines = self.text_handler.load_file(file_path)
            self.loaded_lines = lines
            self.current_line_index = 0
            
            # Create text display area
            self.create_text_display()
            
            # Bind navigation hotkeys
            self.bind_navigation_hotkeys()
            
            # Display first line
            self.display_current_line()
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except FileNotFoundError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {str(e)}")
    
    def create_text_display(self):
        """Create the text display area with configuration-based styling."""
        if self.text_display_area is not None:
            # Remove existing display area
            self.text_display_area.destroy()
        
        # Create text display frame
        display_frame = ttk.Frame(self.root)
        display_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))
        
        # Configure grid weights for expansion
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)
        display_frame.columnconfigure(0, weight=1)
        
        # Create text display widget with configuration
        self.text_display_area = tk.Text(
            display_frame,
            wrap=tk.WORD,  # Word-boundary wrapping
            width=self.config_data['text']['width'],  # Configurable width in characters
            font=(self.config_data['text']['font'], self.config_data['text']['size']),
            fg=self.config_data['text']['color'],
            bg=self.config_data['background']['color'],
            state='disabled'  # Make read-only
        )
        
        # Note: Text widget justify is handled during text insertion, not widget configuration
        
        # Calculate and set display height
        height = self.calculate_display_height()
        self.text_display_area.configure(height=height)
        
        # Apply padding configuration
        padding = self.config_data['text']['padding']
        
        # Grid the text display area with padding
        self.text_display_area.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), 
                                   padx=padding, pady=padding)
    
    def calculate_display_height(self):
        """Calculate display height based on screen size and configuration."""
        # Get screen height
        screen_height = self.root.winfo_screenheight()
        
        # Calculate available height (screen height - window chrome - file selection area)
        available_height = screen_height - 150  # Account for window chrome and file selection
        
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
            
            # Insert new text with alignment
            self.text_display_area.insert('1.0', current_text)
            
            # Apply text alignment using tags
            alignment = self.config_data['text']['alignment']
            if alignment == 'center':
                self.text_display_area.tag_configure('center', justify='center')
                self.text_display_area.tag_add('center', '1.0', tk.END)
            elif alignment == 'right':
                self.text_display_area.tag_configure('right', justify='right')
                self.text_display_area.tag_add('right', '1.0', tk.END)
            # 'left' is default, no tag needed
            
            # Disable text widget to make it read-only
            self.text_display_area.configure(state='disabled')
        else:
            # Enable text widget for editing
            self.text_display_area.configure(state='normal')
            
            # Clear existing content
            self.text_display_area.delete('1.0', tk.END)
            
            # Disable text widget to make it read-only
            self.text_display_area.configure(state='disabled')
    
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
        self.check_signals()
        self.root.mainloop()
    
    def signal_handler(self, sig, frame):
        """Handle Ctrl+C gracefully."""
        print('\nReceived Ctrl+C, exiting gracefully...')
        self.root.quit()
        self.root.destroy()
    
    def check_signals(self):
        """Check for signals periodically."""
        # This method allows signal handling to work with tkinter
        self.root.after(100, self.check_signals)
    
    def on_closing(self):
        """Handle window closing gracefully."""
        self.root.quit()
        self.root.destroy()
