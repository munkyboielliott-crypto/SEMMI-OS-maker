# SEMMI Quick Start Guide

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

### Create a new OS
```bash
python semmi.py create MyOS --description "My first OS" --desktop blue
```

### Run your OS
```bash
python semmi.py run projects/MyOS/MyOS.sem
```

### List all projects
```bash
python semmi.py list
```

### Add applications
```bash
python semmi.py add-app MyOS TextEditor --path /bin/editor --icon editor.png
python semmi.py add-app MyOS Browser --path /bin/firefox --icon browser.png
```

### Add folders
```bash
python semmi.py add-folder MyOS Documents --path /home
python semmi.py add-folder MyOS Downloads --path /home
```

### Add files
```bash
python semmi.py add-file MyOS readme.txt --path /home --content "Welcome to MyOS"
```

### Export/Import
```bash
python semmi.py export MyOS myos.json
python semmi.py import myos.json AnotherOS
```

### Validate OS file
```bash
python semmi.py validate projects/MyOS/MyOS.sem
```

## TC (Text Commands) Format

Create `.tc` files with these commands:

```
OS: OSName -> Description
DESKTOP: wallpaper_name
FOLDER: foldername @ /path
FILE: filename @ /path = content
APP: AppName -> /path/to/app @ icon.png
SETTING: key = value
SHORTCUT: key -> action
```

## Example OS File

See `examples/` directory for sample OS definitions:
- `Linux.tc` - Linux-like OS
- `Windows.tc` - Windows-like OS
- `MacOS.tc` - MacOS-like OS

## Commands inside the OS

Once you run an OS with `semmi run`, you can use these commands:

- `ls` / `dir` - List files
- `cd <path>` - Change directory
- `pwd` - Show current path
- `cat <file>` - View file
- `echo <message>` - Print text
- `tree` - Show directory tree
- `apps` - List applications
- `run <app>` - Launch app
- `ps` - Show processes
- `status` - Show system info
- `clear` - Clear screen
- `help` - Show help
- `exit` - Exit OS

## Project Structure

```
SEMMI/
├── src/
│   ├── cli/           # CLI interface
│   ├── core/          # OS engine
│   ├── gui/           # (Optional GUI viewer)
│   └── utils/         # Utilities
├── examples/          # Sample OS definitions
├── projects/          # Your OS projects
├── semmi.py           # Entry point
└── requirements.txt   # Dependencies
```

## File Formats

### .sem files
Binary SEMMI OS files - portable, compact format for running OSes

### .tc files
Text Command format - human-readable OS definitions

### .json files
JSON format for editing OS definitions in text editors

## Tips

1. Start with one of the example OS files
2. Use `python semmi.py validate` to check syntax
3. Export to JSON to edit your OS in a text editor
4. Use `python semmi.py list` to manage your projects
5. The `SEMMI_Projects` directory is in your home folder

Enjoy creating your own operating systems!
