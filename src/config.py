"""
Configuration management for SubReader.
"""
import yaml
import os
from pathlib import Path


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
