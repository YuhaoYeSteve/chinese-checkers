#!/usr/bin/env python3
import sys
import os

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from chinese_checkers.main import main

if __name__ == "__main__":
    main()
