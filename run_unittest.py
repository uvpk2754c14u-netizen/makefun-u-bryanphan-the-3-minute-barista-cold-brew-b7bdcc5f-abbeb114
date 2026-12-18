import sys
import os

# Add the bot directory to the path
sys.path.insert(0, os.path.dirname(__file__))

import unittest
from test_main import TestMakeFunEntry

# Create a test suite
suite = unittest.TestLoader().loadTestsFromTestCase(TestMakeFunEntry)

# Run the suite
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)

# Exit with appropriate code
sys.exit(0 if result.wasSuccessful() else 1)