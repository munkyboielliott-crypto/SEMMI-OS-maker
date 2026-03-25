#!/usr/bin/env python3
"""
SEMMI - OS Maker CLI Setup and Configuration
"""
import os
import sys
from pathlib import Path

def setup_semmi():
    """Setup SEMMI project"""
    print("SEMMI Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ is required")
        return False
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Check dependencies
    try:
        import click
        print("✓ click module found")
    except ImportError:
        print("❌ click module not found. Run: pip install -r requirements.txt")
        return False
    
    # Create projects directory
    projects_dir = Path.home() / 'SEMMI_Projects'
    projects_dir.mkdir(exist_ok=True)
    print(f"✓ Projects directory: {projects_dir}")
    
    print("\n✓ SEMMI is ready!")
    print(f"\nRun: python semmi.py --help")
    return True

if __name__ == '__main__':
    setup_semmi()
