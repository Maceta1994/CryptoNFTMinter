# test_cryptonftminter.py
"""
Tests for CryptoNFTMinter module.
"""

import unittest
from cryptonftminter import CryptoNFTMinter

class TestCryptoNFTMinter(unittest.TestCase):
    """Test cases for CryptoNFTMinter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoNFTMinter()
        self.assertIsInstance(instance, CryptoNFTMinter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoNFTMinter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
