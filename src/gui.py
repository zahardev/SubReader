"""
GUI components for SubReader using tkinter.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from text_handler import TextHandler


class SubReaderGUI:
    """Main GUI class for SubReader application."""
    
    def __init__(self, root=None):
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
        
        # Create GUI components
        self.create_widgets()
    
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
        self.run_button.grid(row=0, column=3)
    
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
            # Load and validate file
            lines = self.text_handler.load_file(file_path)
            
            # If we get here, file is valid
            # For now, just show success message
            # In Step 5, we'll implement the text display area
            messagebox.showinfo("Success", f"File loaded successfully!\nLines: {len(lines)}")
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
        except FileNotFoundError as e:
            messagebox.showerror("Error", str(e))
        except Exception as e:
            messagebox.showerror("Error", f"Unexpected error: {str(e)}")
    
    def run(self):
        """Start the GUI application."""
        self.root.mainloop()
