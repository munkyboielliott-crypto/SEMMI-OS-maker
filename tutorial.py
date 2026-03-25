"""
Quick tutorial and learning guide for SEMMI
"""
import click
from pathlib import Path


def show_tutorial():
    """Show interactive tutorial"""
    click.clear()
    click.secho("""
╔══════════════════════════════════════════════════════════════╗
║                  SEMMI - OS MAKER TUTORIAL                   ║
║                  Learn by Creating Your OS                   ║
╚══════════════════════════════════════════════════════════════╝
    """, fg='cyan', bold=True)
    
    tutorial_steps = [
        {
            'title': 'Step 1: Create Your First OS',
            'description': 'Let\'s create a basic operating system',
            'command': 'python semmi.py create MyFirstOS --description "My first OS"',
            'explanation': '''
This creates a new OS project with a default configuration including:
- Documents and Applications folders
- A TextEditor application
- Basic settings (theme: light)

Your project files are stored in ~/SEMMI_Projects/MyFirstOS/
            '''
        },
        {
            'title': 'Step 2: View Your Project',
            'description': 'See what was created',
            'command': 'python semmi.py list',
            'explanation': '''
This shows all your OS projects with their file sizes.
You'll see MyFirstOS listed with its .sem file.
            '''
        },
        {
            'title': 'Step 3: Run Your OS',
            'description': 'Boot up your custom OS',
            'command': 'cd SEMMI && python semmi.py run projects/MyFirstOS/MyFirstOS.sem',
            'explanation': '''
This launches your OS in an interactive shell!
You're now inside your virtual operating system.
Try these commands:
  ls          - List files
  apps        - See installed applications
  run TextEditor - Launch the TextEditor app
  ps          - View running processes
  status      - Check system info
  help        - See all available commands
            '''
        },
        {
            'title': 'Step 4: Customize Your OS',
            'description': 'Add your own applications and files',
            'command': '''python semmi.py add-app MyFirstOS Calculator --path /bin/calc --icon calc.png
python semmi.py add-folder MyFirstOS Pictures --path /home
python semmi.py add-file MyFirstOS welcome.txt --path /home --content "Welcome to MyOS!"''',
            'explanation': '''
You can add components to your OS in multiple ways:

1. Using CLI commands (shown above)
2. Editing the commands.tc file directly
3. Exporting to JSON, editing, then importing

Each change rebuilds your .sem file automatically.
            '''
        },
        {
            'title': 'Step 5: Create from TC File',
            'description': 'Define an OS using text commands',
            'command': '''Create a file: myos.tc
OS: DesktopOS -> My Custom Desktop
DESKTOP: ocean_blue
FOLDER: Documents @ /
FOLDER: Downloads @ /
APP: Browser -> /apps/browser @ browser.png
SETTING: theme = dark

Then import:
python semmi.py import myos.tc DesktopOS''',
            'explanation': '''
TC (Text Commands) is a simple format for defining OSes:

OS: name -> description        - Define the OS
DESKTOP: wallpaper_name        - Set theme
FOLDER: name @ path            - Create folders
FILE: name @ path = content    - Create files
APP: name -> path @ icon       - Add applications
SETTING: key = value           - OS settings
SHORTCUT: key -> action        - Keyboard shortcuts

This is the foundation of SEMMI!
            '''
        },
        {
            'title': 'Step 6: Export and Share',
            'description': 'Save your OS as JSON',
            'command': 'python semmi.py export MyFirstOS myos.json',
            'explanation': '''
Exporting to JSON gives you a human-readable file:
- Edit it in any text editor
- Share it with others
- Version control friendly
- Easy to understand the structure

Import it back anytime:
python semmi.py import myos.json MyImportedOS
            '''
        }
    ]
    
    for i, step in enumerate(tutorial_steps, 1):
        click.secho(f"\n{'='*60}", fg='cyan')
        click.secho(f"  {step['title']}", fg='cyan', bold=True)
        click.secho(f"{'='*60}\n", fg='cyan')
        
        click.secho(f"📝 {step['description']}\n", fg='yellow')
        
        click.secho("Command:", fg='green', bold=True)
        click.secho(f"  {step['command']}\n", fg='white')
        
        click.secho("Explanation:", fg='green', bold=True)
        click.secho(step['explanation'], fg='white')
        
        if i < len(tutorial_steps):
            click.prompt("Press Enter to continue")
            click.clear()
    
    click.secho("\n✨ You've completed the SEMMI tutorial! ✨\n", fg='green', bold=True)
    click.secho("Next steps:\n", fg='cyan')
    click.secho("  1. Try the example OS files in examples/", fg='white')
    click.secho("  2. Create your own customized OS", fg='white')
    click.secho("  3. Explore the commands inside the OS", fg='white')
    click.secho("  4. Combine multiple features to build complex OSes", fg='white')
    click.secho("\nFor more help, run: python semmi.py --help\n", fg='cyan')


if __name__ == '__main__':
    show_tutorial()
