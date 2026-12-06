"""
Configuration management for SubReader.
"""
import logging
import yaml
import os
from pathlib import Path

logger = logging.getLogger(__name__)


class Config:
    """Configuration management class for SubReader."""
    
    def __init__(self):
        """Initialize configuration manager."""
        self.project_root = Path(__file__).parent.parent
        self.default_config_path = self.project_root / "config" / "config.yaml"
    
    def load_config(self, config_path=None):
        """
        Load configuration from YAML file.
        
        Args:
            config_path (str, optional): Path to config file. 
                                       Defaults to default config.yaml.
        
        Returns:
            dict: Configuration data
        """
        if config_path is None:
            config_path = self.default_config_path
        
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config_data = yaml.safe_load(f)
            
            if not self.validate_config(config_data):
                raise ValueError("Configuration validation failed")
            
            return config_data
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        except yaml.YAMLError as e:
            raise ValueError(f"Invalid YAML in configuration file: {e}")
    
    def validate_config(self, config_data):
        """
        Validate that configuration contains all required fields.
        
        Args:
            config_data (dict): Configuration data to validate
        
        Returns:
            bool: True if valid, False otherwise
        """
        if not isinstance(config_data, dict):
            return False
        
        required_sections = ['background', 'text', 'window', 'hotkeys', 'icon', 'layout']
        for section in required_sections:
            if section not in config_data:
                return False
        
        # Validate background section
        if 'color' not in config_data['background']:
            return False
        
        # Validate text section
        text_required = ['font', 'size', 'color', 'alignment', 'width', 'padding']
        for field in text_required:
            if field not in config_data['text']:
                return False
        
        # Validate window section
        window_required = ['width', 'height', 'fullscreen']
        for field in window_required:
            if field not in config_data['window']:
                return False
        
        # Validate hotkeys section
        hotkey_required = ['forward', 'backward']
        for field in hotkey_required:
            if field not in config_data['hotkeys']:
                return False
        
        # Validate icon section
        icon_required = ['primary', 'fallback']
        for field in icon_required:
            if field not in config_data['icon']:
                return False
        
        # Validate layout section
        layout_required = ['top_margin', 'horizontal_padding', 'file_frame_padding', 'grid_padding']
        for field in layout_required:
            if field not in config_data['layout']:
                return False
        
        return True
    
    def get_background_color(self, config_data):
        """
        Get background color from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            str: Background color in hex format
        """
        return config_data['background']['color']
    
    def get_text_settings(self, config_data):
        """
        Get text formatting settings from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            dict: Text formatting settings
        """
        return config_data['text']
    
    def get_hotkey_settings(self, config_data):
        """
        Get hotkey settings from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            dict: Hotkey settings
        """
        return config_data['hotkeys']
    
    def get_text_width(self, config_data):
        """
        Get text width setting from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            int: Text width in pixels
        """
        return config_data['text']['width']
    
    def get_text_padding(self, config_data):
        """
        Get text padding setting from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            int: Text padding in pixels
        """
        return config_data['text']['padding']
    
    def get_icon_settings(self, config_data):
        """
        Get icon settings from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            dict: Icon settings with primary, fallback, and enabled keys
        """
        return config_data['icon']
    
    def get_layout_settings(self, config_data):
        """
        Get layout and spacing settings from configuration.
        
        Args:
            config_data (dict): Configuration data
        
        Returns:
            dict: Layout settings with spacing and padding values
        """
        return config_data['layout']
    
    def get_user_preferences_dir(self):
        """
        Get user preferences directory following XDG Base Directory specification.
        
        Returns:
            Path: Path to user preferences directory
        
        Fallback order:
        1. XDG_CONFIG_HOME/subreader (if XDG_CONFIG_HOME is set)
        2. ~/.config/subreader (default XDG location)
        3. ~/.subreader (fallback if .config doesn't exist)
        """
        # Try XDG_CONFIG_HOME first
        xdg_config_home = os.environ.get('XDG_CONFIG_HOME')
        if xdg_config_home:
            return Path(xdg_config_home) / 'subreader'
        
        # Fallback to ~/.config/subreader (standard XDG location)
        config_dir = Path.home() / '.config' / 'subreader'
        
        # Check if .config directory exists or can be created
        if self._can_create_directory(config_dir):
            return config_dir
        
        # Final fallback to ~/.subreader
        return Path.home() / '.subreader'
    
    def get_user_preferences_file(self):
        """
        Get user preferences file path.
        
        Returns:
            Path: Path to preferences.yaml file
        """
        return self.get_user_preferences_dir() / 'preferences.yaml'
    
    def _can_create_directory(self, directory_path):
        """
        Check if a directory can be created.
        
        Args:
            directory_path (Path): Path to directory to check
        
        Returns:
            bool: True if directory can be created, False otherwise
        """
        try:
            # Check if parent directory exists
            if directory_path.parent.exists():
                return True
            
            # Try to create parent directory
            directory_path.parent.mkdir(parents=True, exist_ok=True)
            return True
        except (OSError, PermissionError):
            return False
    
    def load_user_preferences(self):
        """
        Load user preferences from file with fallback to defaults.
        
        Returns:
            dict: User preferences data with default values if file doesn't exist or is corrupted
        """
        preferences_file = self.get_user_preferences_file()
        
        # Ensure directory exists
        preferences_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Try to load existing preferences
        if preferences_file.exists():
            try:
                with open(preferences_file, 'r', encoding='utf-8') as f:
                    preferences = yaml.safe_load(f)
                
                # Validate preferences structure
                if self._validate_user_preferences(preferences):
                    return preferences
                logger.warning("Invalid preferences structure in %s; using defaults", preferences_file)
            except (yaml.YAMLError, OSError):
                logger.warning("Cannot read preferences %s; using defaults", preferences_file, exc_info=True)
        
        # Return default preferences and save them to file
        default_preferences = self._get_default_user_preferences()
        self.save_user_preferences(default_preferences)
        return default_preferences
    
    def save_user_preferences(self, preferences):
        """
        Save user preferences to file.
        
        Args:
            preferences (dict): Preferences data to save
        """
        preferences_file = self.get_user_preferences_file()
        
        # Ensure directory exists
        preferences_file.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            # Update metadata with current timestamp
            if 'metadata' not in preferences:
                preferences['metadata'] = {}
            preferences['metadata']['last_updated'] = self._get_current_timestamp()
            
            # Write preferences to file
            with open(preferences_file, 'w', encoding='utf-8') as f:
                yaml.dump(preferences, f, default_flow_style=False, sort_keys=False)
                
            logger.debug("Saved preferences to %s", preferences_file)
        except OSError:
            # Don't raise: the app keeps working without saved preferences
            logger.exception("Cannot save preferences to %s", preferences_file)
    
    def _get_default_user_preferences(self):
        """
        Get default user preferences structure.
        
        Returns:
            dict: Default preferences data
        """
        return {
            'window': {
                'last_width': 800,
                'last_height': 600,
                'last_x': 100,
                'last_y': 100,
                'remember_geometry': True,
                'remember_position': False
            },
            'files': {
                'last_file_path': '',
                'auto_load_last_file': False
            },
            'metadata': {
                'version': '1.3.0',
                'last_updated': self._get_current_timestamp()
            }
        }
    
    def _validate_user_preferences(self, preferences):
        """
        Validate user preferences structure.
        
        Args:
            preferences (dict): Preferences data to validate
        
        Returns:
            bool: True if valid, False otherwise
        """
        if not isinstance(preferences, dict):
            return False
        
        # Check required sections
        required_sections = ['window', 'files', 'metadata']
        for section in required_sections:
            if section not in preferences or not isinstance(preferences[section], dict):
                return False
        
        # Check window section
        window_required = ['last_width', 'last_height', 'last_x', 'last_y', 'remember_geometry', 'remember_position']
        for field in window_required:
            if field not in preferences['window']:
                return False
        
        # Check files section
        files_required = ['last_file_path', 'auto_load_last_file']
        for field in files_required:
            if field not in preferences['files']:
                return False
        
        # Check metadata section
        metadata_required = ['version', 'last_updated']
        for field in metadata_required:
            if field not in preferences['metadata']:
                return False
        
        return True
    
    def _get_current_timestamp(self):
        """
        Get current timestamp in ISO format.
        
        Returns:
            str: Current timestamp in YYYY-MM-DDTHH:MM:SS format
        """
        from datetime import datetime
        return datetime.now().strftime('%Y-%m-%dT%H:%M:%S')