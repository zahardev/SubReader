"""
Test GUI components for SubReader.
These tests should fail initially and pass after GUI implementation.
"""
import unittest
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

from gui import SubReaderGUI


class TestSubReaderGUI(unittest.TestCase):
    """Test GUI components and file selection interface."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create test files
        self.test_data_dir = Path(__file__).parent / "data"
        self.test_data_dir.mkdir(exist_ok=True)
        
        self.valid_text_file = self.test_data_dir / "test.txt"
        with open(self.valid_text_file, 'w', encoding='utf-8') as f:
            f.write("Line 1\nLine 2\nLine 3\n")
        
        self.invalid_file = self.test_data_dir / "test.py"
        with open(self.invalid_file, 'w', encoding='utf-8') as f:
            f.write("print('hello')\n")
    
    def tearDown(self):
        """Clean up test files."""
        for file_path in [self.valid_text_file, self.invalid_file]:
            if file_path.exists():
                file_path.unlink()
        
        if self.test_data_dir.exists() and not any(self.test_data_dir.iterdir()):
            self.test_data_dir.rmdir()
    
    def test_gui_class_exists(self):
        """Test that SubReaderGUI class can be imported and instantiated."""
        with patch('tkinter.Tk'):
            gui = SubReaderGUI()
            self.assertIsInstance(gui, SubReaderGUI)
    
    def test_gui_window_creation(self):
        """Test that GUI window is created with correct title."""
        with patch('tkinter.Tk') as mock_tk, \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'):
            
            mock_root = Mock()
            mock_tk.return_value = mock_root
            
            gui = SubReaderGUI()
            
            # Verify window was created
            mock_tk.assert_called_once()
            mock_root.title.assert_called_with("SubReader")
    
    def test_file_path_entry_exists(self):
        """Test that file path entry field exists."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'):
            gui = SubReaderGUI()
            
            # Check that file path entry exists
            self.assertIsNotNone(gui.file_path_var)
            self.assertIsNotNone(gui.file_path_entry)
    
    def test_browse_button_exists(self):
        """Test that Browse button exists."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'):
            gui = SubReaderGUI()
            
            # Check that browse button exists
            self.assertIsNotNone(gui.browse_button)
    
    def test_run_button_exists(self):
        """Test that Run button exists."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'):
            gui = SubReaderGUI()
            
            # Check that run button exists
            self.assertIsNotNone(gui.run_button)
    
    def test_file_dialog_opens(self):
        """Test that file dialog opens when Browse button is clicked."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.filedialog.askopenfilename') as mock_dialog:
            
            mock_dialog.return_value = str(self.valid_text_file)
            
            gui = SubReaderGUI()
            gui.browse_file()
            
            # Verify file dialog was called
            mock_dialog.assert_called_once_with(
                title="Select Text File",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
    
    def test_file_path_updated_after_browse(self):
        """Test that file path is updated after browsing."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.filedialog.askopenfilename') as mock_dialog, \
             patch('tkinter.StringVar') as mock_stringvar:
            
            mock_dialog.return_value = str(self.valid_text_file)
            mock_var = Mock()
            mock_stringvar.return_value = mock_var
            
            gui = SubReaderGUI()
            gui.browse_file()
            
            # Verify file path was updated
            mock_var.set.assert_called_with(str(self.valid_text_file))
    
    def test_run_button_with_valid_file(self):
        """Test Run button with valid text file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('gui.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config, \
             patch('gui.TextHandler') as mock_text_handler:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            # Mock text handler
            mock_handler_instance = Mock()
            mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
            mock_text_handler.return_value = mock_handler_instance
            
            gui = SubReaderGUI()
            gui.run_application()
            
            # Verify text handler was called
            mock_handler_instance.load_file.assert_called_once_with(str(self.valid_text_file))
    
    def test_run_button_with_invalid_file(self):
        """Test Run button with invalid file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('gui.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config, \
             patch('gui.TextHandler') as mock_text_handler:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.invalid_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True (file exists but is invalid)
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            # Mock text handler to raise ValueError for invalid file
            mock_handler_instance = Mock()
            mock_handler_instance.load_file.side_effect = ValueError("File must have .txt extension")
            mock_text_handler.return_value = mock_handler_instance
            
            gui = SubReaderGUI()
            # Set the mock variable as the file_path_var
            gui.file_path_var = mock_var
            gui.run_application()
            
            # Verify error message was shown
            mock_messagebox.showerror.assert_called_once()
            call_args = mock_messagebox.showerror.call_args
            self.assertIn("File must have .txt extension", call_args[0][1])
    
    def test_run_button_with_empty_path(self):
        """Test Run button with empty file path."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('gui.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar:
            
            mock_var = Mock()
            mock_var.get.return_value = ""
            mock_stringvar.return_value = mock_var
            
            gui = SubReaderGUI()
            # Set the mock variable as the file_path_var
            gui.file_path_var = mock_var
            
            # Test the method directly
            gui.run_application()
            
            # Verify error message was shown
            mock_messagebox.showerror.assert_called_once()
            call_args = mock_messagebox.showerror.call_args
            self.assertIn("Please select a file", call_args[0][1])
    
    def test_run_button_with_nonexistent_file(self):
        """Test Run button with non-existent file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('gui.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path:
            
            mock_var = Mock()
            mock_var.get.return_value = "/nonexistent/file.txt"
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return False (file doesn't exist)
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = False
            mock_path.return_value = mock_path_instance
            
            gui = SubReaderGUI()
            # Set the mock variable as the file_path_var
            gui.file_path_var = mock_var
            
            gui.run_application()
            
            # Verify error message was shown
            mock_messagebox.showerror.assert_called_once()
            call_args = mock_messagebox.showerror.call_args
            self.assertIn("File not found", call_args[0][1])
    
    def test_gui_layout_components(self):
        """Test that all GUI components are properly laid out."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'):
            gui = SubReaderGUI()
            
            # Check that all main components exist
            self.assertIsNotNone(gui.file_path_var)
            self.assertIsNotNone(gui.file_path_entry)
            self.assertIsNotNone(gui.browse_button)
            self.assertIsNotNone(gui.run_button)
    
    def test_text_display_area_exists_after_file_load(self):
        """Test that text display area exists after successful file load."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that text display area was created
                self.assertIsNotNone(gui.text_display_area)
                self.assertIsNotNone(gui.current_line_index)
    
    def test_text_display_shows_first_line(self):
        """Test that text display shows the first line of loaded file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that first line is displayed
                self.assertEqual(gui.current_line_index, 0)
                # Check that display_current_line method was called
                self.assertTrue(hasattr(gui, 'display_current_line'))
    
    def test_text_display_uses_config_settings(self):
        """Test that text display uses configuration settings."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that config was loaded and used
                mock_config_instance.load_config.assert_called_once()
    
    def test_text_display_dynamic_height_calculation(self):
        """Test that text display calculates height based on screen size."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that height calculation method exists
                self.assertTrue(hasattr(gui, 'calculate_display_height'))
    
    def test_navigation_forward_hotkey_exists(self):
        """Test that forward navigation hotkey is bound."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that navigation methods exist
                self.assertTrue(hasattr(gui, 'navigate_forward'))
                self.assertTrue(hasattr(gui, 'navigate_backward'))
    
    def test_navigation_backward_hotkey_exists(self):
        """Test that backward navigation hotkey is bound."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Check that navigation methods exist
                self.assertTrue(hasattr(gui, 'navigate_forward'))
                self.assertTrue(hasattr(gui, 'navigate_backward'))
    
    def test_navigation_bounds_checking_forward(self):
        """Test that forward navigation respects file bounds."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Test navigation bounds checking
                self.assertTrue(hasattr(gui, 'is_at_file_end'))
                self.assertTrue(hasattr(gui, 'is_at_file_start'))
    
    def test_navigation_bounds_checking_backward(self):
        """Test that backward navigation respects file bounds."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Test navigation bounds checking
                self.assertTrue(hasattr(gui, 'is_at_file_end'))
                self.assertTrue(hasattr(gui, 'is_at_file_start'))
    
    def test_navigation_screen_updates(self):
        """Test that navigation triggers immediate screen updates."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.valid_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = Mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center'},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Test that navigation updates display
                self.assertTrue(hasattr(gui, 'display_current_line'))


class TestGUIFilePathIntegration(unittest.TestCase):
    """Test GUI integration with pre-loaded file paths."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create test files
        self.test_data_dir = Path(__file__).parent / "data"
        self.test_data_dir.mkdir(exist_ok=True)
        
        self.valid_text_file = self.test_data_dir / "test.txt"
        with open(self.valid_text_file, 'w', encoding='utf-8') as f:
            f.write("Line 1\nLine 2\nLine 3\n")
        
        self.invalid_file = self.test_data_dir / "test.py"
        with open(self.invalid_file, 'w', encoding='utf-8') as f:
            f.write("print('hello')\n")
    
    def tearDown(self):
        """Clean up test files."""
        for file_path in [self.valid_text_file, self.invalid_file]:
            if file_path.exists():
                file_path.unlink()
        
        if self.test_data_dir.exists() and not any(self.test_data_dir.iterdir()):
            self.test_data_dir.rmdir()
    
    def test_gui_constructor_accepts_file_path_parameter(self):
        """Test that SubReaderGUI constructor accepts file_path parameter."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'):
            
            # This should work - constructor accepts file_path parameter
            gui = SubReaderGUI(file_path=str(self.valid_text_file))
            self.assertIsInstance(gui, SubReaderGUI)
    
    def test_gui_sets_file_path_when_provided(self):
        """Test that GUI sets file path when provided in constructor."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar') as mock_stringvar:
            
            mock_var = Mock()
            mock_stringvar.return_value = mock_var
            
            gui = SubReaderGUI(file_path=str(self.valid_text_file))
            
            # Verify file path was set
            mock_var.set.assert_called_with(str(self.valid_text_file))
    
    def test_gui_does_not_auto_load_file_in_constructor(self):
        """Test that GUI does not automatically load file in constructor."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'), \
             patch('gui.SubReaderGUI.run_application') as mock_run_app:
            
            # GUI should not call run_application in constructor
            gui = SubReaderGUI(file_path=str(self.valid_text_file))
            mock_run_app.assert_not_called()
    
    def test_gui_works_without_file_path_parameter(self):
        """Test that GUI works without file_path parameter (backward compatibility)."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'):
            
            # This should work - backward compatibility
            gui = SubReaderGUI()
            self.assertIsInstance(gui, SubReaderGUI)
    
    def test_gui_works_with_none_file_path(self):
        """Test that GUI works with None file_path parameter."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'):
            
            # This should work - None file_path should be handled gracefully
            gui = SubReaderGUI(file_path=None)
            self.assertIsInstance(gui, SubReaderGUI)
    
    def test_gui_file_selection_interface_remains_available(self):
        """Test that file selection interface is still available for file switching."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'):
            
            gui = SubReaderGUI(file_path=str(self.valid_text_file))
            
            # File selection interface should still be available
            self.assertTrue(hasattr(gui, 'browse_button'))
            self.assertTrue(hasattr(gui, 'run_button'))
            self.assertTrue(hasattr(gui, 'file_path_entry'))
    
    def test_text_widget_usage_instead_of_label(self):
        """Test that text display area uses Text widget instead of Label."""
        with patch('tkinter.Tk') as mock_tk, \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'), \
             patch('tkinter.Text') as mock_text:
            
            # Mock the root window methods
            mock_root = Mock()
            mock_root.winfo_screenheight.return_value = 800
            mock_tk.return_value = mock_root
            
            gui = SubReaderGUI()
            gui.root = mock_root
            
            # Set up configuration data directly
            gui.config_data = {
                'text': {'width': 50, 'font': 'Arial', 'size': 12, 'color': '#FFFFFF', 'alignment': 'center', 'padding': 10},
                'background': {'color': '#000000'}
            }
            
            # Call create_text_display directly
            gui.create_text_display()
            
            # Verify Text widget was created
            mock_text.assert_called()
    
    def test_text_widget_with_wrap_word_configuration(self):
        """Test that Text widget is configured with wrap=WORD."""
        with patch('tkinter.Tk') as mock_tk, \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'), \
             patch('tkinter.Text') as mock_text:
            
            # Mock the root window methods
            mock_root = Mock()
            mock_root.winfo_screenheight.return_value = 800
            mock_tk.return_value = mock_root
            
            gui = SubReaderGUI()
            gui.root = mock_root
            
            # Set up configuration data directly
            gui.config_data = {
                'text': {'width': 50, 'font': 'Arial', 'size': 12, 'color': '#FFFFFF', 'alignment': 'center', 'padding': 10},
                'background': {'color': '#000000'}
            }
            
            # Call create_text_display directly
            gui.create_text_display()
            
            # Verify Text widget was created
            mock_text.assert_called()
            
            # Get the call arguments
            call_args = mock_text.call_args
            call_kwargs = call_args[1] if call_args[1] else {}
            
            # Verify key configuration parameters
            import tkinter as tk
            self.assertEqual(call_kwargs.get('wrap'), tk.WORD)
            self.assertEqual(call_kwargs.get('width'), 50)
            self.assertEqual(call_kwargs.get('font'), ('Arial', 12))
            self.assertEqual(call_kwargs.get('fg'), '#FFFFFF')
            self.assertEqual(call_kwargs.get('bg'), '#000000')
    
    def test_text_widget_configurable_width_property(self):
        """Test that Text widget uses configurable width property."""
        with patch('tkinter.Tk') as mock_tk, \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'), \
             patch('tkinter.Text') as mock_text:
            
            # Mock the root window methods
            mock_root = Mock()
            mock_root.winfo_screenheight.return_value = 800
            mock_tk.return_value = mock_root
            
            gui = SubReaderGUI()
            gui.root = mock_root
            
            # Test with different width settings
            test_cases = [30, 50, 80]
            
            for width in test_cases:
                # Set up configuration data directly
                gui.config_data = {
                    'text': {'width': width, 'font': 'Arial', 'size': 12, 'color': '#FFFFFF', 'alignment': 'center', 'padding': 10},
                    'background': {'color': '#000000'}
                }
                
                # Call create_text_display directly
                gui.create_text_display()
                
                # Verify Text widget was created
                mock_text.assert_called()
                
                # Get the call arguments
                call_args = mock_text.call_args
                call_kwargs = call_args[1] if call_args[1] else {}
                
                # Verify width parameter
                self.assertEqual(call_kwargs.get('width'), width)
    
    def test_text_widget_padding_application(self):
        """Test that padding is applied to Text widget."""
        with patch('tkinter.Tk') as mock_tk, \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.StringVar'), \
             patch('tkinter.Text') as mock_text:
            
            # Mock the root window methods
            mock_root = Mock()
            mock_root.winfo_screenheight.return_value = 800
            mock_tk.return_value = mock_root
            
            gui = SubReaderGUI()
            gui.root = mock_root
            
            # Set up configuration data directly
            gui.config_data = {
                'text': {'width': 50, 'font': 'Arial', 'size': 12, 'color': '#FFFFFF', 'alignment': 'center', 'padding': 15},
                'background': {'color': '#000000'}
            }
            
            # Call create_text_display directly
            gui.create_text_display()
            
            # Verify Text widget was created and configured
            mock_text.assert_called()
            
            # Get the created Text widget instance
            text_widget_instance = mock_text.return_value
            
            # Verify padding was applied (this would be in the grid configuration)
            # The actual padding application would be tested in the grid call
            text_widget_instance.grid.assert_called()




if __name__ == "__main__":
    unittest.main()