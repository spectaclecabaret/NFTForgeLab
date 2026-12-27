# test_nftforgelab.py
"""
Tests for NFTForgeLab module.
"""

import unittest
from nftforgelab import NFTForgeLab

class TestNFTForgeLab(unittest.TestCase):
    """Test cases for NFTForgeLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTForgeLab()
        self.assertIsInstance(instance, NFTForgeLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTForgeLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
