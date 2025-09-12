"""
Test project structure and basic imports.
These tests should fail initially and pass after project setup.
"""
import unittest
import os
import sys
from pathlib import Path

# Add src to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root / "src"))


class TestProjectStructure(unittest.TestCase):
    """Test that project structure is correctly set up."""
    
    def test_project_directories_exist(self):
        """Test that required directories exist."""
        project_root = Path(__file__).parent.parent
        
        # Check main directories
        self.assertTrue((project_root / "src").exists(), "src/ directory should exist")
        self.assertTrue((project_root / "tests").exists(), "tests/ directory should exist")
        self.assertTrue((project_root / "config").exists(), "config/ directory should exist")
        self.assertTrue((project_root / "docs").exists(), "docs/ directory should exist")
    
    def test_src_module_files_exist(self):
        """Test that main module files exist in src/."""
        project_root = Path(__file__).parent.parent
        src_dir = project_root / "src"
        
        # Check main module files
        self.assertTrue((src_dir / "__init__.py").exists(), "__init__.py should exist in src/")
        self.assertTrue((src_dir / "main.py").exists(), "main.py should exist in src/")
        self.assertTrue((src_dir / "config.py").exists(), "config.py should exist in src/")
        self.assertTrue((src_dir / "text_handler.py").exists(), "text_handler.py should exist in src/")
        self.assertTrue((src_dir / "gui.py").exists(), "gui.py should exist in src/")
        self.assertTrue((src_dir / "navigation.py").exists(), "navigation.py should exist in src/")
    
    def test_config_file_exists(self):
        """Test that config.yaml exists."""
        project_root = Path(__file__).parent.parent
        config_file = project_root / "config" / "config.yaml"
        self.assertTrue(config_file.exists(), "config.yaml should exist in config/")
    
    def test_requirements_file_exists(self):
        """Test that requirements.txt exists."""
        project_root = Path(__file__).parent.parent
        requirements_file = project_root / "requirements.txt"
        self.assertTrue(requirements_file.exists(), "requirements.txt should exist")
    
    def test_basic_imports_work(self):
        """Test that basic module imports work."""
        # These should work after creating the files
        try:
            # Test imports from src directory
            sys.path.insert(0, str(project_root / "src"))
            import config
            import text_handler
            import gui
            import navigation
            # main.py uses relative imports, so we'll skip it in this test
        except ImportError as e:
            self.fail(f"Basic imports should work: {e}")


if __name__ == "__main__":
    unittest.main()
