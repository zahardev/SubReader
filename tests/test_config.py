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
            },
            'icon': {
                'primary': 'favicon_48x48.png',
                'fallback': 'favicon6.png'
            },
            'layout': {
                'top_margin': 50,
                'horizontal_padding': 50,
                'file_frame_padding': 10,
                'grid_padding': 15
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
            'hotkeys': {'forward': 'n', 'backward': 'Shift+n'},
            'icon': {
                'primary': 'favicon_48x48.png',
                'fallback': 'favicon6.png'
            },
            'layout': {
                'top_margin': 50,
                'horizontal_padding': 50,
                'file_frame_padding': 10,
                'grid_padding': 15
            }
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
    
    def test_get_user_preferences_dir_xdg_compliance(self):
        """Test that get_user_preferences_dir follows XDG Base Directory specification."""
        config = Config()
        prefs_dir = config.get_user_preferences_dir()
        
        # Should be a Path object
        self.assertIsInstance(prefs_dir, Path)
        
        # Should be in user's home directory
        self.assertTrue(str(prefs_dir).startswith(str(Path.home())))
        
        # Should contain 'subreader' in the path
        self.assertIn('subreader', str(prefs_dir))
    
    def test_get_user_preferences_dir_xdg_config_home(self):
        """Test XDG_CONFIG_HOME environment variable handling."""
        import os
        from pathlib import Path
        
        # Save original environment
        original_xdg_config_home = os.environ.get('XDG_CONFIG_HOME')
        
        try:
            # Set custom XDG_CONFIG_HOME
            custom_config_home = str(Path.home() / 'custom_config')
            os.environ['XDG_CONFIG_HOME'] = custom_config_home
            
            config = Config()
            prefs_dir = config.get_user_preferences_dir()
            
            # Should use custom XDG_CONFIG_HOME
            expected_path = Path(custom_config_home) / 'subreader'
            self.assertEqual(prefs_dir, expected_path)
            
        finally:
            # Restore original environment
            if original_xdg_config_home is not None:
                os.environ['XDG_CONFIG_HOME'] = original_xdg_config_home
            elif 'XDG_CONFIG_HOME' in os.environ:
                del os.environ['XDG_CONFIG_HOME']
    
    def test_get_user_preferences_dir_default_fallback(self):
        """Test default fallback to ~/.config/subreader when XDG_CONFIG_HOME not set."""
        import os
        
        # Save original environment
        original_xdg_config_home = os.environ.get('XDG_CONFIG_HOME')
        
        try:
            # Remove XDG_CONFIG_HOME if it exists
            if 'XDG_CONFIG_HOME' in os.environ:
                del os.environ['XDG_CONFIG_HOME']
            
            config = Config()
            prefs_dir = config.get_user_preferences_dir()
            
            # Should fallback to ~/.config/subreader
            expected_path = Path.home() / '.config' / 'subreader'
            self.assertEqual(prefs_dir, expected_path)
            
        finally:
            # Restore original environment
            if original_xdg_config_home is not None:
                os.environ['XDG_CONFIG_HOME'] = original_xdg_config_home
    
    def test_get_user_preferences_file(self):
        """Test that get_user_preferences_file returns correct file path."""
        config = Config()
        prefs_file = config.get_user_preferences_file()
        
        # Should be a Path object
        self.assertIsInstance(prefs_file, Path)
        
        # Should be named 'preferences.yaml'
        self.assertEqual(prefs_file.name, 'preferences.yaml')
        
        # Should be in the preferences directory
        prefs_dir = config.get_user_preferences_dir()
        self.assertEqual(prefs_file.parent, prefs_dir)
    
    def test_user_preferences_directory_creation(self):
        """Test that user preferences directory can be created."""
        import tempfile
        import os
        from pathlib import Path
        
        config = Config()
        prefs_dir = config.get_user_preferences_dir()
        
        # Test that directory creation doesn't raise an error
        try:
            prefs_dir.mkdir(parents=True, exist_ok=True)
            self.assertTrue(prefs_dir.exists())
            self.assertTrue(prefs_dir.is_dir())
        finally:
            # Clean up - only if we created it in a test location
            if 'test' in str(prefs_dir) and prefs_dir.exists():
                import shutil
                shutil.rmtree(prefs_dir, ignore_errors=True)
    
    def test_load_user_preferences_default_structure(self):
        """Test that load_user_preferences returns default preferences structure."""
        config = Config()
        preferences = config.load_user_preferences()
        
        # Should return a dictionary
        self.assertIsInstance(preferences, dict)
        
        # Should have window section
        self.assertIn('window', preferences)
        self.assertIsInstance(preferences['window'], dict)
        
        # Should have files section
        self.assertIn('files', preferences)
        self.assertIsInstance(preferences['files'], dict)
        
        # Should have metadata section
        self.assertIn('metadata', preferences)
        self.assertIsInstance(preferences['metadata'], dict)
        
        # Check window preferences structure
        window_prefs = preferences['window']
        self.assertIn('last_width', window_prefs)
        self.assertIn('last_height', window_prefs)
        self.assertIn('last_x', window_prefs)
        self.assertIn('last_y', window_prefs)
        self.assertIn('remember_geometry', window_prefs)
        self.assertIn('remember_position', window_prefs)
        
        # Check files preferences structure
        files_prefs = preferences['files']
        self.assertIn('last_file_path', files_prefs)
        self.assertIn('auto_load_last_file', files_prefs)
        
        # Check metadata structure
        metadata = preferences['metadata']
        self.assertIn('version', metadata)
        self.assertIn('last_updated', metadata)
    
    def test_load_user_preferences_missing_file(self):
        """Test that load_user_preferences creates default preferences when file doesn't exist."""
        import tempfile
        import os
        from pathlib import Path
        
        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_config_dir = Path(temp_dir) / 'subreader'
            temp_prefs_file = temp_config_dir / 'preferences.yaml'
            
            # Ensure file doesn't exist
            self.assertFalse(temp_prefs_file.exists())
            
            # Mock the get_user_preferences_file method to return our temp file
            config = Config()
            original_method = config.get_user_preferences_file
            config.get_user_preferences_file = lambda: temp_prefs_file
            
            try:
                preferences = config.load_user_preferences()
                
                # Should return default preferences
                self.assertIsInstance(preferences, dict)
                self.assertIn('window', preferences)
                self.assertIn('files', preferences)
                self.assertIn('metadata', preferences)
                
                # Should have created the preferences file
                self.assertTrue(temp_prefs_file.exists())
                
            finally:
                # Restore original method
                config.get_user_preferences_file = original_method
    
    def test_save_user_preferences(self):
        """Test that save_user_preferences writes preferences to file."""
        import tempfile
        import yaml
        from pathlib import Path
        
        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_config_dir = Path(temp_dir) / 'subreader'
            temp_config_dir.mkdir(parents=True, exist_ok=True)
            temp_prefs_file = temp_config_dir / 'preferences.yaml'
            
            # Mock the get_user_preferences_file method to return our temp file
            config = Config()
            original_method = config.get_user_preferences_file
            config.get_user_preferences_file = lambda: temp_prefs_file
            
            try:
                # Test preferences data
                test_preferences = {
                    'window': {
                        'last_width': 1024,
                        'last_height': 768,
                        'last_x': 100,
                        'last_y': 200,
                        'remember_geometry': True,
                        'remember_position': False
                    },
                    'files': {
                        'last_file_path': '/home/user/test.txt',
                        'auto_load_last_file': True
                    },
                    'metadata': {
                        'version': '1.3.0',
                        'last_updated': '2025-09-13T13:06:55'
                    }
                }
                
                # Save preferences
                config.save_user_preferences(test_preferences)
                
                # Verify file was created
                self.assertTrue(temp_prefs_file.exists())
                
                # Verify file content
                with open(temp_prefs_file, 'r', encoding='utf-8') as f:
                    saved_preferences = yaml.safe_load(f)
                
                self.assertEqual(saved_preferences, test_preferences)
                
            finally:
                # Restore original method
                config.get_user_preferences_file = original_method
    
    def test_load_user_preferences_corrupted_file(self):
        """Test that load_user_preferences handles corrupted YAML files gracefully."""
        import tempfile
        from pathlib import Path
        
        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_config_dir = Path(temp_dir) / 'subreader'
            temp_config_dir.mkdir(parents=True, exist_ok=True)
            temp_prefs_file = temp_config_dir / 'preferences.yaml'
            
            # Create a corrupted YAML file
            with open(temp_prefs_file, 'w', encoding='utf-8') as f:
                f.write('invalid: yaml: content: [')
            
            # Mock the get_user_preferences_file method to return our temp file
            config = Config()
            original_method = config.get_user_preferences_file
            config.get_user_preferences_file = lambda: temp_prefs_file
            
            try:
                preferences = config.load_user_preferences()
                
                # Should return default preferences when file is corrupted
                self.assertIsInstance(preferences, dict)
                self.assertIn('window', preferences)
                self.assertIn('files', preferences)
                self.assertIn('metadata', preferences)
                
            finally:
                # Restore original method
                config.get_user_preferences_file = original_method
    
    def test_save_user_preferences_io_error(self):
        """Test that save_user_preferences handles I/O errors gracefully."""
        import tempfile
        from pathlib import Path
        
        # Create a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_config_dir = Path(temp_dir) / 'subreader'
            temp_config_dir.mkdir(parents=True, exist_ok=True)
            
            # Create a file that we'll make read-only to cause I/O error
            temp_prefs_file = temp_config_dir / 'preferences.yaml'
            temp_prefs_file.touch()
            temp_prefs_file.chmod(0o444)  # Read-only
            
            # Mock the get_user_preferences_file method to return our temp file
            config = Config()
            original_method = config.get_user_preferences_file
            config.get_user_preferences_file = lambda: temp_prefs_file
            
            try:
                test_preferences = {
                    'window': {'last_width': 800},
                    'files': {'last_file_path': ''},
                    'metadata': {'version': '1.3.0'}
                }
                
                # Should not raise an exception, should handle gracefully
                config.save_user_preferences(test_preferences)
                
                # If we get here, the error was handled gracefully
                self.assertTrue(True)
                
            except Exception as e:
                # If an exception is raised, it should be a specific type we can handle
                self.fail(f"save_user_preferences should handle I/O errors gracefully, but raised: {e}")
                
            finally:
                # Restore original method and file permissions
                config.get_user_preferences_file = original_method
                try:
                    temp_prefs_file.chmod(0o644)  # Restore write permissions
                except:
                    pass


if __name__ == "__main__":
    unittest.main()
