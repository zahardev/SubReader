"""
Integration tests for SubReader complete workflow.
These tests verify that all components work together correctly.
"""
import unittest
import os
import sys
import tempfile
from pathlib import Path
from unittest.mock import Mock, patch

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))
sys.path.insert(0, str(Path(__file__).parent))

from gui import SubReaderGUI
from text_handler import TextHandler
from config import Config
from gui_test_support import start_gui_test_environment, stop_gui_test_environment, make_config_mock


def setUpModule():
    start_gui_test_environment()


def tearDownModule():
    stop_gui_test_environment()


class TestSubReaderIntegration(unittest.TestCase):
    """Test complete SubReader workflow integration."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Create test files
        self.test_data_dir = Path(__file__).parent / "data"
        self.test_data_dir.mkdir(exist_ok=True)
        
        # Create various test files
        self.small_text_file = self.test_data_dir / "integration_test.txt"
        self.empty_file = self.test_data_dir / "empty_test.txt"
        self.single_line_file = self.test_data_dir / "single_line.txt"
        
        # Create test files with known content
        with open(self.small_text_file, 'w', encoding='utf-8') as f:
            f.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\n")
        
        with open(self.empty_file, 'w', encoding='utf-8') as f:
            pass  # Empty file
        
        with open(self.single_line_file, 'w', encoding='utf-8') as f:
            f.write("Only one line\n")
    
    def tearDown(self):
        """Clean up test files."""
        for file_path in [self.small_text_file, self.empty_file, self.single_line_file]:
            if file_path.exists():
                file_path.unlink()
        
        if self.test_data_dir.exists() and not any(self.test_data_dir.iterdir()):
            self.test_data_dir.rmdir()
    
    def test_complete_workflow_small_file(self):
        """Test complete workflow with a small text file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.Text'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.small_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = make_config_mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center', 'width': 50, 'padding': 10},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config_instance.get_hotkey_settings.return_value = {
                'forward': 'Ctrl+n', 
                'backward': 'Ctrl+Shift+n'
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3", "Line 4", "Line 5"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Verify complete workflow
                self.assertIsNotNone(gui.config_data)
                self.assertIsNotNone(gui.loaded_lines)
                self.assertEqual(gui.current_line_index, 0)
                self.assertIsNotNone(gui.text_display_area)
                self.assertTrue(hasattr(gui, 'navigate_forward'))
                self.assertTrue(hasattr(gui, 'navigate_backward'))
                self.assertTrue(hasattr(gui, 'bind_navigation_hotkeys'))
    
    def test_complete_workflow_empty_file(self):
        """Test complete workflow with an empty file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.Text'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.empty_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = make_config_mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center', 'width': 50, 'padding': 10},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config_instance.get_hotkey_settings.return_value = {
                'forward': 'Ctrl+n', 
                'backward': 'Ctrl+Shift+n'
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = []  # Empty file
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Verify empty file handling
                self.assertIsNotNone(gui.config_data)
                self.assertEqual(len(gui.loaded_lines), 0)
                self.assertEqual(gui.current_line_index, 0)
                self.assertIsNotNone(gui.text_display_area)
                self.assertTrue(gui.is_at_file_end())
                self.assertTrue(gui.is_at_file_start())
    
    def test_complete_workflow_single_line_file(self):
        """Test complete workflow with a single line file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.Text'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.single_line_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = make_config_mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center', 'width': 50, 'padding': 10},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config_instance.get_hotkey_settings.return_value = {
                'forward': 'Ctrl+n', 
                'backward': 'Ctrl+Shift+n'
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Only one line"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Verify single line file handling
                self.assertIsNotNone(gui.config_data)
                self.assertEqual(len(gui.loaded_lines), 1)
                self.assertEqual(gui.current_line_index, 0)
                self.assertIsNotNone(gui.text_display_area)
                self.assertTrue(gui.is_at_file_end())
                self.assertTrue(gui.is_at_file_start())
    
    def test_navigation_workflow_complete_file(self):
        """Test complete navigation workflow through a multi-line file."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.Text'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.small_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config
            mock_config_instance = make_config_mock()
            mock_config_instance.load_config.return_value = {
                'background': {'color': '#000000'},
                'text': {'font': 'Arial', 'size': 24, 'color': '#FFFFFF', 'alignment': 'center', 'width': 50, 'padding': 10},
                'window': {'width': 800, 'height': 600, 'fullscreen': False},
                'hotkeys': {'forward': 'Ctrl+n', 'backward': 'Ctrl+Shift+n'}
            }
            mock_config_instance.get_hotkey_settings.return_value = {
                'forward': 'Ctrl+n', 
                'backward': 'Ctrl+Shift+n'
            }
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Line 1", "Line 2", "Line 3", "Line 4", "Line 5"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Test navigation through entire file
                self.assertEqual(gui.current_line_index, 0)
                self.assertTrue(gui.is_at_file_start())
                self.assertFalse(gui.is_at_file_end())
                
                # Navigate forward through file
                gui.navigate_forward()
                self.assertEqual(gui.current_line_index, 1)
                self.assertFalse(gui.is_at_file_start())
                self.assertFalse(gui.is_at_file_end())
                
                gui.navigate_forward()
                self.assertEqual(gui.current_line_index, 2)
                
                gui.navigate_forward()
                self.assertEqual(gui.current_line_index, 3)
                
                gui.navigate_forward()
                self.assertEqual(gui.current_line_index, 4)
                self.assertFalse(gui.is_at_file_start())
                self.assertTrue(gui.is_at_file_end())
                
                # Navigate backward through file
                gui.navigate_backward()
                self.assertEqual(gui.current_line_index, 3)
                self.assertFalse(gui.is_at_file_start())
                self.assertFalse(gui.is_at_file_end())
                
                gui.navigate_backward()
                gui.navigate_backward()
                gui.navigate_backward()
                self.assertEqual(gui.current_line_index, 0)
                self.assertTrue(gui.is_at_file_start())
                self.assertFalse(gui.is_at_file_end())
    
    def test_config_integration_complete(self):
        """Test that configuration system integrates properly with all components."""
        with patch('tkinter.Tk'), \
             patch('tkinter.ttk.Frame'), \
             patch('tkinter.ttk.LabelFrame'), \
             patch('tkinter.ttk.Label'), \
             patch('tkinter.ttk.Entry'), \
             patch('tkinter.ttk.Button'), \
             patch('tkinter.Text'), \
             patch('tkinter.messagebox'), \
             patch('tkinter.StringVar') as mock_stringvar, \
             patch('pathlib.Path') as mock_path, \
             patch('gui.Config') as mock_config:
            
            mock_var = Mock()
            mock_var.get.return_value = str(self.small_text_file)
            mock_stringvar.return_value = mock_var
            
            # Mock Path.exists() to return True
            mock_path_instance = Mock()
            mock_path_instance.exists.return_value = True
            mock_path.return_value = mock_path_instance
            
            # Mock config with specific values
            mock_config_instance = make_config_mock()
            test_config = {
                'background': {'color': '#FF0000'},  # Red background
                'text': {'font': 'Courier', 'size': 32, 'color': '#00FF00', 'alignment': 'left', 'width': 60, 'padding': 15},  # Different settings
                'window': {'width': 1024, 'height': 768, 'fullscreen': True},
                'hotkeys': {'forward': 'Ctrl+Right', 'backward': 'Ctrl+Left'}  # Different hotkeys
            }
            mock_config_instance.load_config.return_value = test_config
            mock_config_instance.get_hotkey_settings.return_value = test_config['hotkeys']
            mock_config.return_value = mock_config_instance
            
            gui = SubReaderGUI()
            
            # Mock the text handler
            with patch('gui.TextHandler') as mock_text_handler:
                mock_handler_instance = Mock()
                mock_handler_instance.load_file.return_value = ["Test line"]
                mock_text_handler.return_value = mock_handler_instance
                
                gui.run_application()
                
                # Verify config integration
                self.assertEqual(gui.config_data, test_config)
                self.assertIsNotNone(gui.text_display_area)
                # Config should be loaded and used throughout the application


if __name__ == "__main__":
    unittest.main()
