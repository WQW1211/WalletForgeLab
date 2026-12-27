# test_walletforgelab.py
"""
Tests for WalletForgeLab module.
"""

import unittest
from walletforgelab import WalletForgeLab

class TestWalletForgeLab(unittest.TestCase):
    """Test cases for WalletForgeLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = WalletForgeLab()
        self.assertIsInstance(instance, WalletForgeLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = WalletForgeLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
