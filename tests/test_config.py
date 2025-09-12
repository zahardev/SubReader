"""
Test configuration system for SubReader.
These tests should fail initially and pass after config implementation.
"""
import unittest
import os
import sys
import tempfile
import yaml
from pathlib import Path

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

from config import Config


class TestConfig(unittest.TestCase):
    """Test configuration loading and validation."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_config_data = {
            'background': {
                'color': '#000000'
            },
            'text': {
                'font': 'Arial',
                'size': 24,
                'color': '#FFFFFF',
                'alignment': 'center',
                'width': 50,
                'padding': 10
            },
            'window': {
                'width': 800,
                'height': 600,
                'fullscreen': False
            },
            'hotkeys': {
                'forward': 'Ctrl+n',
                'backward': 'Ctrl+Shift+n'
            }
        }
    
    def test_config_class_exists(self):
        """Test that Config class can be imported and instantiated."""
        config = Config()
        self.assertIsInstance(config, Config)
    
    def test_load_default_config(self):
        """Test loading default configuration from config.yaml."""
        config = Config()
        config_data = config.load_config()
        
        # Check that config data is loaded
        self.assertIsInstance(config_data, dict)
        self.assertIn('background', config_data)
        self.assertIn('text', config_data)
        self.assertIn('window', config_data)
        self.assertIn('hotkeys', config_data)
    
    def test_config_has_required_fields(self):
        """Test that config contains all required fields."""
        config = Config()
        config_data = config.load_config()
        
        # Check background settings
        self.assertIn('color', config_data['background'])
        
        # Check text settings
        self.assertIn('font', config_data['text'])
        self.assertIn('size', config_data['text'])
        self.assertIn('color', config_data['text'])
        self.assertIn('alignment', config_data['text'])
        
        # Check window settings
        self.assertIn('width', config_data['window'])
        self.assertIn('height', config_data['window'])
        self.assertIn('fullscreen', config_data['window'])
        
        # Check hotkey settings
        self.assertIn('forward', config_data['hotkeys'])
        self.assertIn('backward', config_data['hotkeys'])
    
    def test_config_validation(self):
        """Test that config validation works correctly."""
        config = Config()
        
        # Test valid config
        valid_config = self.test_config_data
        self.assertTrue(config.validate_config(valid_config))
        
        # Test invalid config (missing required field)
        invalid_config = {'background': {'color': '#000000'}}  # Missing other sections
        self.assertFalse(config.validate_config(invalid_config))
    
    def test_get_background_color(self):
        """Test getting background color from config."""
        config = Config()
        config_data = config.load_config()
        bg_color = config.get_background_color(config_data)
        
        self.assertIsInstance(bg_color, str)
        self.assertTrue(bg_color.startswith('#'))
        self.assertEqual(len(bg_color), 7)  # #RRGGBB format
    
    def test_get_text_settings(self):
        """Test getting text settings from config."""
        config = Config()
        config_data = config.load_config()
        text_settings = config.get_text_settings(config_data)
        
        self.assertIsInstance(text_settings, dict)
        self.assertIn('font', text_settings)
        self.assertIn('size', text_settings)
        self.assertIn('color', text_settings)
        self.assertIn('alignment', text_settings)
    
    def test_get_hotkey_settings(self):
        """Test getting hotkey settings from config."""
        config = Config()
        config_data = config.load_config()
        hotkey_settings = config.get_hotkey_settings(config_data)
        
        self.assertIsInstance(hotkey_settings, dict)
        self.assertIn('forward', hotkey_settings)
        self.assertIn('backward', hotkey_settings)
    
    def test_load_custom_config_file(self):
        """Test loading configuration from a custom file."""
        # Create temporary config file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.yaml', delete=False) as f:
            yaml.dump(self.test_config_data, f)
            temp_config_path = f.name
        
        try:
            config = Config()
            config_data = config.load_config(temp_config_path)
            
            self.assertEqual(config_data['background']['color'], '#000000')
            self.assertEqual(config_data['text']['font'], 'Arial')
            self.assertEqual(config_data['hotkeys']['forward'], 'Ctrl+n')
        finally:
            # Clean up temporary file
            os.unlink(temp_config_path)
    
    def test_get_text_width(self):
        """Test getting text width from configuration."""
        config = Config()
        width = config.get_text_width(self.test_config_data)
        self.assertEqual(width, 50)
    
    def test_get_text_padding(self):
        """Test getting text padding from configuration."""
        config = Config()
        padding = config.get_text_padding(self.test_config_data)
        self.assertEqual(padding, 10)
    
    def test_config_validation_with_width_padding(self):
        """Test that configuration validation includes width and padding."""
        config = Config()
        
        # Test valid config with width and padding
        valid_config = {
            'background': {'color': '#000000'},
            'text': {
                'font': 'Arial',
                'size': 24,
                'color': '#FFFFFF',
                'alignment': 'center',
                'width': 50,
                'padding': 10
            },
            'window': {'width': 800, 'height': 600, 'fullscreen': False},
            'hotkeys': {'forward': 'n', 'backward': 'Shift+n'}
        }
        self.assertTrue(config.validate_config(valid_config))
        
        # Test invalid config missing width
        invalid_config = valid_config.copy()
        del invalid_config['text']['width']
        self.assertFalse(config.validate_config(invalid_config))
        
        # Test invalid config missing padding
        invalid_config = valid_config.copy()
        del invalid_config['text']['padding']
        self.assertFalse(config.validate_config(invalid_config))


if __name__ == "__main__":
    unittest.main()
