"""
Test text file handling for SubReader.
These tests should fail initially and pass after text handler implementation.
"""
import unittest
import os
import sys
import tempfile
from pathlib import Path

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))

from text_handler import TextHandler


class TestTextHandler(unittest.TestCase):
    """Test text file reading and processing."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_data_dir = Path(__file__).parent / "data"
        self.test_data_dir.mkdir(exist_ok=True)
        
        # Create test files
        self.small_text_file = self.test_data_dir / "small.txt"
        self.large_text_file = self.test_data_dir / "large.txt"
        self.non_utf8_file = self.test_data_dir / "non_utf8.txt"
        self.empty_file = self.test_data_dir / "empty.txt"
        
        # Create small text file
        with open(self.small_text_file, 'w', encoding='utf-8') as f:
            f.write("Line 1\nLine 2\nLine 3\n")
        
        # Create large text file (simulate 5MB+ file)
        with open(self.large_text_file, 'w', encoding='utf-8') as f:
            # Write enough content to exceed 5MB
            for i in range(100000):  # This should be large enough
                f.write(f"This is line {i} with some additional text to make it longer\n")
        
        # Create non-UTF-8 file (latin-1 encoding)
        with open(self.non_utf8_file, 'w', encoding='latin-1') as f:
            f.write("Line with latin-1 encoding: café\n")
        
        # Create empty file
        with open(self.empty_file, 'w', encoding='utf-8') as f:
            pass  # Empty file
    
    def tearDown(self):
        """Clean up test files."""
        # Clean up test files
        for file_path in [self.small_text_file, self.large_text_file, 
                         self.non_utf8_file, self.empty_file]:
            if file_path.exists():
                file_path.unlink()
        
        # Remove test data directory if empty
        if self.test_data_dir.exists() and not any(self.test_data_dir.iterdir()):
            self.test_data_dir.rmdir()
    
    def test_text_handler_class_exists(self):
        """Test that TextHandler class can be imported and instantiated."""
        handler = TextHandler()
        self.assertIsInstance(handler, TextHandler)
    
    def test_load_small_text_file(self):
        """Test loading a small text file."""
        handler = TextHandler()
        lines = handler.load_file(str(self.small_text_file))
        
        self.assertIsInstance(lines, list)
        self.assertEqual(len(lines), 3)
        self.assertEqual(lines[0], "Line 1")
        self.assertEqual(lines[1], "Line 2")
        self.assertEqual(lines[2], "Line 3")
    
    def test_load_empty_file(self):
        """Test loading an empty file."""
        handler = TextHandler()
        lines = handler.load_file(str(self.empty_file))
        
        self.assertIsInstance(lines, list)
        self.assertEqual(len(lines), 0)
    
    def test_file_size_validation(self):
        """Test that files larger than 5MB are rejected."""
        handler = TextHandler()
        
        # This should raise an exception for large files
        with self.assertRaises(ValueError) as context:
            handler.load_file(str(self.large_text_file))
        
        self.assertIn("File size exceeds 5MB limit", str(context.exception))
    
    def test_utf8_encoding_validation(self):
        """Test that non-UTF-8 files are rejected."""
        handler = TextHandler()
        
        # This should raise an exception for non-UTF-8 files
        with self.assertRaises(ValueError) as context:
            handler.load_file(str(self.non_utf8_file))
        
        self.assertIn("File must be UTF-8 encoded", str(context.exception))
    
    def test_nonexistent_file(self):
        """Test handling of non-existent files."""
        handler = TextHandler()
        nonexistent_file = self.test_data_dir / "nonexistent.txt"
        
        with self.assertRaises(FileNotFoundError):
            handler.load_file(str(nonexistent_file))
    
    def test_invalid_file_extension(self):
        """Test that non-.txt files are rejected."""
        handler = TextHandler()
        
        # Create a non-.txt file
        invalid_file = self.test_data_dir / "test.py"
        with open(invalid_file, 'w', encoding='utf-8') as f:
            f.write("print('hello')\n")
        
        try:
            with self.assertRaises(ValueError) as context:
                handler.load_file(str(invalid_file))
            
            self.assertIn("File must have .txt extension", str(context.exception))
        finally:
            if invalid_file.exists():
                invalid_file.unlink()
    
    def test_get_line_count(self):
        """Test getting line count from loaded file."""
        handler = TextHandler()
        lines = handler.load_file(str(self.small_text_file))
        line_count = handler.get_line_count()
        
        self.assertEqual(line_count, 3)
    
    def test_get_line_by_index(self):
        """Test getting specific line by index."""
        handler = TextHandler()
        handler.load_file(str(self.small_text_file))
        
        self.assertEqual(handler.get_line(0), "Line 1")
        self.assertEqual(handler.get_line(1), "Line 2")
        self.assertEqual(handler.get_line(2), "Line 3")
    
    def test_get_line_invalid_index(self):
        """Test getting line with invalid index."""
        handler = TextHandler()
        handler.load_file(str(self.small_text_file))
        
        # Test negative index
        with self.assertRaises(IndexError):
            handler.get_line(-1)
        
        # Test index beyond file length
        with self.assertRaises(IndexError):
            handler.get_line(10)
    
    def test_file_validation_methods(self):
        """Test individual validation methods."""
        handler = TextHandler()
        
        # Test file extension validation
        self.assertTrue(handler._is_txt_file("test.txt"))
        self.assertFalse(handler._is_txt_file("test.py"))
        self.assertFalse(handler._is_txt_file("test"))
        
        # Test file size validation
        self.assertTrue(handler._is_file_size_valid(str(self.small_text_file)))
        self.assertFalse(handler._is_file_size_valid(str(self.large_text_file)))
        
        # Test UTF-8 validation
        self.assertTrue(handler._is_utf8_encoded(str(self.small_text_file)))
        self.assertFalse(handler._is_utf8_encoded(str(self.non_utf8_file)))


if __name__ == "__main__":
    unittest.main()
