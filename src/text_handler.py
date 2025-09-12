"""
Text file handling and processing for SubReader.
"""
import os
from pathlib import Path


class TextHandler:
    """Text file handling class for SubReader."""
    
    def __init__(self):
        """Initialize text handler."""
        self.lines = []
        self.file_path = None
        self.max_file_size = 5 * 1024 * 1024  # 5MB in bytes
    
    def load_file(self, file_path):
        """
        Load and validate a text file.
        
        Args:
            file_path (str): Path to the text file to load
        
        Returns:
            list: List of lines from the file
        
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If file validation fails
        """
        file_path = Path(file_path)
        
        # Check if file exists
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Validate file extension
        if not self._is_txt_file(str(file_path)):
            raise ValueError("File must have .txt extension")
        
        # Validate file size
        if not self._is_file_size_valid(str(file_path)):
            raise ValueError("File size exceeds 5MB limit")
        
        # Validate UTF-8 encoding
        if not self._is_utf8_encoded(str(file_path)):
            raise ValueError("File must be UTF-8 encoded")
        
        # Load file content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.lines = f.readlines()
            
            # Remove trailing newlines from each line
            self.lines = [line.rstrip('\n\r') for line in self.lines]
            self.file_path = str(file_path)
            
            return self.lines
        except UnicodeDecodeError:
            raise ValueError("File must be UTF-8 encoded")
    
    def get_line_count(self):
        """
        Get the number of lines in the loaded file.
        
        Returns:
            int: Number of lines
        """
        return len(self.lines)
    
    def get_line(self, index):
        """
        Get a specific line by index.
        
        Args:
            index (int): Line index (0-based)
        
        Returns:
            str: Line content
        
        Raises:
            IndexError: If index is out of range
        """
        if index < 0 or index >= len(self.lines):
            raise IndexError(f"Line index {index} is out of range (0-{len(self.lines)-1})")
        
        return self.lines[index]
    
    def _is_txt_file(self, file_path):
        """
        Check if file has .txt extension.
        
        Args:
            file_path (str): Path to file
        
        Returns:
            bool: True if file has .txt extension
        """
        return Path(file_path).suffix.lower() == '.txt'
    
    def _is_file_size_valid(self, file_path):
        """
        Check if file size is within the 5MB limit.
        
        Args:
            file_path (str): Path to file
        
        Returns:
            bool: True if file size is valid
        """
        try:
            file_size = os.path.getsize(file_path)
            return file_size <= self.max_file_size
        except OSError:
            return False
    
    def _is_utf8_encoded(self, file_path):
        """
        Check if file is UTF-8 encoded.
        
        Args:
            file_path (str): Path to file
        
        Returns:
            bool: True if file is UTF-8 encoded
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                f.read()
            return True
        except UnicodeDecodeError:
            return False
