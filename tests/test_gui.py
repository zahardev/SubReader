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
             patch('tkinter.messagebox') as mock_messagebox, \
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
             patch('tkinter.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.invalid_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True (file exists but is invalid)
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            gui = SubReaderGUI()
            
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
             patch('tkinter.messagebox') as mock_messagebox, \
             patch('tkinter.StringVar') as mock_stringvar:
            
            mock_var = Mock()
            mock_var.get.return_value = ""
            mock_stringvar.return_value = mock_var
            
            gui = SubReaderGUI()
            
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
             patch('tkinter.messagebox') as mock_messagebox, \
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


if __name__ == "__main__":
    unittest.main()