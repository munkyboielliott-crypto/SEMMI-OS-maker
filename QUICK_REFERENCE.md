# SEMMI - Quick Reference Guide

## Running an OS

### Method 1: Direct Python (always works)
```bash
python semmi.py run SEMMI_Projects/TestOS2/TestOS2.sem
```

### Method 2: SEM- command (after PATH setup - easier!)
```bash
SEM- SEMMI_Projects/TestOS2/TestOS2.sem
```

### Method 3: Use absolute path
```bash
C:\Users\munky\OneDrive\Desktop\SEMMI\SEM-.bat SEMMI_Projects/TestOS2/TestOS2.sem
```

## Building an OS - 3 Methods

### Method 1: Using CLI Commands

Create a new OS:
```bash
python semmi.py create MyOS --description "My Custom OS"
```

Add components:
```bash
python semmi.py add-app MyOS TextEditor --path /bin/editor
python semmi.py add-folder MyOS Documents --path /home
python semmi.py add-file MyOS readme.txt --path /home --content "Welcome!"
```

### Method 2: Using Text Commands (TC Format)

Create a file `myos.tc`:
```
OS: MyOS -> My Custom Operating System
DESKTOP: blue
FOLDER: Documents @ /
FOLDER: Applications @ /
FILE: readme.txt @ / = Welcome to MyOS
APP: TextEditor -> /bin/editor @ editor.png
APP: Calculator -> /bin/calc @ calc.png
SETTING: theme = light
SHORTCUT: Ctrl+C -> terminate
```

Import it:
```bash
python semmi.py import myos.tc MyOS
```

### Method 3: Manual JSON Editing

Export to JSON:
```bash
python semmi.py export MyOS myos.json
```

Edit `myos.json` in any text editor, then import:
```bash
python semmi.py import myos.json MyOS
```

## Common Commands

| Command | What it does |
|---------|------------|
| `python semmi.py create <name>` | Create new OS |
| `python semmi.py run <file.sem>` | Run an OS |
| `python semmi.py list` | List all projects |
| `python semmi.py add-app <os> <app>` | Add application |
| `python semmi.py add-folder <os> <folder>` | Add folder |
| `python semmi.py add-file <os> <file>` | Add file |
| `python semmi.py delete <os>` | Delete project |
| `python semmi.py export <os> <json>` | Export to JSON |
| `python semmi.py import <json> <os>` | Import from JSON |
| `python semmi.py validate <file.sem>` | Validate OS file |

## Inside the OS Shell

Once running, use these commands:

| Command | Purpose |
|---------|---------|
| `ls` or `dir` | List files |
| `cd <path>` | Change directory |
| `pwd` | Show current path |
| `cat <file>` | View file contents |
| `echo <text>` | Print text |
| `tree` | Show directory tree |
| `apps` | List applications |
| `run <app>` | Launch application |
| `ps` | Show processes |
| `status` | System info |
| `help` | Show all commands |
| `exit` | Quit OS |

## File Locations

- **Projects**: `C:\Users\<username>\SEMMI_Projects\`
- **Project files**: 
  - `commands.tc` - Text command definition
  - `*.sem` - Runnable binary OS file
- **Examples**: `SEMMI\examples\` folder

## Example: Create and Run a Linux-like OS

```bash
# Create from example
python semmi.py import examples/Linux.tc LinuxOS

# List projects
python semmi.py list

# Run it
python semmi.py run SEMMI_Projects/LinuxOS/LinuxOS.sem

# Inside the OS:
# - Type 'help' for commands
# - Try 'apps' to see applications
# - Try 'run Bash' to launch an app
```

## Tips

1. **Use example files** - Check `examples/` folder for Linux, Windows, and MacOS templates
2. **Export and edit** - Export to JSON for easy text-based editing
3. **Validate before running** - Use `validate` command to check .sem files
4. **Share OSes** - Export to JSON to share with others
5. **Batch create** - Use .tc files for rapid OS creation
