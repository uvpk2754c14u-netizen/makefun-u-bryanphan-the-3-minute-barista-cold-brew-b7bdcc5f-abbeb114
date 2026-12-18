#!/usr/bin/env python
"""Simple test runner for MakeFun entry."""

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "unittest", "test_main", "-v"],
    cwd=r"C:\Users\kz998\Desktop\MakeFun4B\work\u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f\bot",
)

sys.exit(result.returncode)