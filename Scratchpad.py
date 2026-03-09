from sublime_plugin import WindowCommand, TextCommand
from sublime import packages_path, run_command, ENCODED_POSITION, load_settings, save_settings
from time import strftime
from os.path import isfile, expanduser, join, dirname
import os

headerText = """
    _____                _       _                     _
   /  ___|              | |     | |                   | |
   \ `--.  ___ _ __ __ _| |_ ___| |__  _ __   __ _  __| |
    `--. \/ __| '__/ _` | __/ __| '_ \| '_ \ / _` |/ _` |
   /\__/ / (__| | | (_| | || (__| | | | |_) | (_| | (_| |
   \____/ \___|_|  \__,_|\__\___|_| |_| .__/ \__,_|\__,_|
                                      | |
                                      |_|

"""

def get_scratchpad_file():
    """Get the scratchpad file path from settings or use default."""
    settings = load_settings('Scratchpad.sublime-settings')
    
    # Get custom path from settings
    custom_path = settings.get('scratchpad_path')
    
    if custom_path:
        # Expand user home directory if present
        custom_path = expanduser(custom_path)
        
        # Ensure the directory exists
        directory = dirname(custom_path)
        if directory and not os.path.exists(directory):
            try:
                os.makedirs(directory)
            except OSError:
                # Fall back to default if directory creation fails
                return packages_path()[:-8] + 'scratchpad.txt'
        
        return custom_path
    else:
        # Use default location (Sublime Text config folder)
        return packages_path()[:-8] + 'scratchpad.txt'

class OpenScratchpadCommand(WindowCommand):
    def run(self):
        scratchpadFile = get_scratchpad_file()
        checkAndFillEmpty(scratchpadFile)
        self.window.open_file(scratchpadFile)

class ScratchpadCommand(WindowCommand):
    def run(self):
        scratchpadFile = get_scratchpad_file()
        global headerText
        checkAndFillEmpty(scratchpadFile)
        count = putTimeStamp(scratchpadFile)
        self.window.open_file(scratchpadFile + ':' + str(count + 1), ENCODED_POSITION)

def checkAndFillEmpty(scratchpadFile):
    global headerText
    if not isfile(scratchpadFile):
        # Ensure directory exists
        directory = dirname(scratchpadFile)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        with open(scratchpadFile, "a") as scratchFile:
            scratchFile.write(headerText)

def putTimeStamp(scratchpadFile):
    timeStamp = "\n\n" + strftime("%c") + " : " + "\n" + "========================" + "\n"
    with open(scratchpadFile, "a") as scratchFile:
        scratchFile.write(timeStamp)
    with open(scratchpadFile) as scratchFile:
        count = sum(1 for line in scratchFile)
    return count