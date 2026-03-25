"""
SEMMI Setup - Add SEM- command to PATH
Enables running: SEM- filename.sem from anywhere
"""
import os
import sys
import subprocess
from pathlib import Path

def setup_sem_command():
    """Setup SEM- command in Windows"""
    
    semmi_dir = Path(__file__).parent.absolute()
    bat_file = semmi_dir / "SEM-.bat"
    
    print("\n" + "="*60)
    print("  SEMMI Setup - Enable SEM- Command")
    print("="*60 + "\n")
    
    print(f"SEMMI Directory: {semmi_dir}\n")
    
    print("To use the SEM- command from anywhere, you have 2 options:\n")
    
    print("OPTION 1: Add SEMMI to PATH (Recommended)")
    print("-" * 60)
    print(f"1. Open 'Environment Variables' on Windows")
    print(f"2. Add this folder to your PATH: {semmi_dir}")
    print(f"3. Restart your terminal")
    print(f"4. Then use: SEM- filename.sem\n")
    
    print("\nOPTION 2: Run from SEMMI directory")
    print("-" * 60)
    print(f"cd {semmi_dir}")
    print(f"SEM- projects/MyOS/MyOS.sem\n")
    
    print("\nOPTION 3: Use full path")
    print("-" * 60)
    print(f"{bat_file} projects/MyOS/MyOS.sem\n")
    
    print("\nTesting SEM- command...")
    print("-" * 60)
    
    try:
        # Try to run the bat file with --help or test
        result = subprocess.run([str(bat_file)], capture_output=True, text=True, timeout=2)
        if "Error" not in result.stdout and "Error" not in result.stderr:
            print("✓ SEM- command is configured!\n")
            return True
    except:
        pass
    
    print("\nManual Setup Instructions:")
    print("-" * 60)
    print("\nOn Windows (PowerShell/CMD):")
    print(f"1. Right-click 'This PC' or 'My Computer'")
    print(f"2. Click 'Properties'")
    print(f"3. Click 'Advanced system settings'")
    print(f"4. Click 'Environment Variables'")
    print(f"5. Under 'System variables', find or create 'Path'")
    print(f"6. Click 'Edit'")
    print(f"7. Click 'New'")
    print(f"8. Add: {semmi_dir}")
    print(f"9. Click OK, OK, OK")
    print(f"10. Restart your terminal\n")
    
    print("After setup, you can use:")
    print("-" * 60)
    print("SEM- projects/MyOS/MyOS.sem")
    print("SEM- SEMMI_Projects/TestOS/TestOS.sem\n")
    
    return False

def main():
    setup_sem_command()
    
    print("\nQuick Start:")
    print("-" * 60)
    print("1. Create an OS:")
    print("   python semmi.py create MyOS\n")
    print("2. Run your OS (method 1):")
    print("   python semmi.py run SEMMI_Projects/MyOS/MyOS.sem\n")
    print("3. Run your OS (method 2 - after PATH setup):")
    print("   SEM- SEMMI_Projects/MyOS/MyOS.sem\n")
    
    print("For detailed guide, run:")
    print("  python build_guide.py\n")
    
    print("For quick reference:")
    print("  Open QUICK_REFERENCE.md\n")

if __name__ == '__main__':
    main()
