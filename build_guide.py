#!/usr/bin/env python3
"""
SEMMI Quick Build Guide
Shows how to create and run a custom OS
"""
import subprocess
import sys
from pathlib import Path

def print_header(text):
    """Print colored header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def main():
    print_header("SEMMI OS Builder - Step by Step Guide")
    
    print("This guide will help you build your first custom OS.\n")
    
    # Step 1: Create OS
    print_header("Step 1: Create a New OS")
    print("Command:")
    print("  python semmi.py create MyFirstOS --description 'My Custom OS'\n")
    
    response = input("Would you like to create this OS now? (y/n): ").strip().lower()
    if response == 'y':
        subprocess.run([sys.executable, 'semmi.py', 'create', 'MyFirstOS', '--description', 'My Custom OS'])
        print("\n✓ OS created successfully!")
    
    # Step 2: View project
    print_header("Step 2: View Your Project")
    print("Your project is stored in:")
    print("  C:\\Users\\<username>\\SEMMI_Projects\\MyFirstOS\\\n")
    print("Files created:")
    print("  • commands.tc  - Text Command definition file")
    print("  • MyFirstOS.sem - Binary SEMMI OS file (runnable)")
    
    # Step 3: Add components
    print_header("Step 3: Add Components to Your OS")
    print("\nYou can add:")
    print("\n1. Applications:")
    print("   python semmi.py add-app MyFirstOS TextEditor --path /bin/editor")
    print("   python semmi.py add-app MyFirstOS Calculator --path /bin/calc")
    
    print("\n2. Folders:")
    print("   python semmi.py add-folder MyFirstOS Documents --path /home")
    print("   python semmi.py add-folder MyFirstOS Downloads --path /home")
    
    print("\n3. Files:")
    print("   python semmi.py add-file MyFirstOS readme.txt --path /home --content 'Welcome!'")
    
    response = input("\nWould you like to add some components? (y/n): ").strip().lower()
    if response == 'y':
        commands = [
            ['add-app', 'MyFirstOS', 'TextEditor', '--path', '/bin/editor'],
            ['add-folder', 'MyFirstOS', 'Documents', '--path', '/home'],
            ['add-file', 'MyFirstOS', 'readme.txt', '--path', '/home', '--content', 'Welcome to MyOS!'],
        ]
        
        for cmd in commands:
            subprocess.run([sys.executable, 'semmi.py'] + cmd)
    
    # Step 4: Run the OS
    print_header("Step 4: Run Your OS")
    print("\nMethods to run your OS:\n")
    print("Method 1 - Using Python:")
    print("  python semmi.py run projects/MyFirstOS/MyFirstOS.sem\n")
    
    print("Method 2 - Using SEM- command:")
    print("  SEM- projects/MyFirstOS/MyFirstOS.sem\n")
    
    response = input("Would you like to run your OS now? (y/n): ").strip().lower()
    if response == 'y':
        subprocess.run([sys.executable, 'semmi.py', 'run', 'SEMMI_Projects/MyFirstOS/MyFirstOS.sem'])
    
    # Step 5: Using TC Format
    print_header("Step 5: Advanced - Using Text Commands (TC)")
    print("\nYou can also create OS files using TC format:")
    print("\n# Create a file: my_os.tc")
    print("OS: AdvancedOS -> A more complex OS")
    print("DESKTOP: dark_blue")
    print("FOLDER: Applications @ /")
    print("FOLDER: Documents @ /home")
    print("FILE: config.txt @ / = System Configuration")
    print("APP: Terminal -> /bin/bash @ terminal.png")
    print("APP: Browser -> /bin/firefox @ browser.png")
    print("SETTING: theme = dark")
    print("\n# Then create the OS:")
    print("python semmi.py import my_os.tc AdvancedOS")
    
    # Summary
    print_header("Next Steps")
    print("\n✓ You now know how to:")
    print("  1. Create new OS projects")
    print("  2. Add applications, folders, and files")
    print("  3. Run your custom OS in simulation mode")
    print("  4. Use TC format for advanced customization")
    
    print("\nUseful Commands:")
    print("  python semmi.py list              - List all projects")
    print("  python semmi.py delete MyFirstOS  - Delete a project")
    print("  python semmi.py export MyFirstOS myos.json  - Export for sharing")
    print("  python semmi.py validate file.sem  - Check if OS file is valid")
    
    print("\nFor more help: python semmi.py --help\n")

if __name__ == '__main__':
    main()
