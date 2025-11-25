# main.py (Entry point for the application)
import tkinter as tk
from ui import CryptoTool
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import os
import sys
from screeninfo import get_monitors

class AutoReloader(FileSystemEventHandler):
    """ Watches for file changes and restarts the script. """
    def on_modified(self, event):
        if event.src_path.endswith(".py"):  # Only reload on Python file changes
            print(f"File {event.src_path} changed, restarting...")
            os.execv(sys.executable, ['python'] + sys.argv)

def start_reloader():
    """ Starts the watchdog observer to monitor file changes. """
    event_handler = AutoReloader()
    observer = Observer()
    observer.schedule(event_handler, path=".", recursive=True)  # Watch current directory
    observer.start() 
    return observer

def move_to_second_screen(root):
    """ Move the Tkinter window to the second monitor if available """
    monitors = get_monitors()
    if len(monitors) > 1:
        second_screen = monitors[1]  # Get second monitor details
        root.geometry(f"800x600+{second_screen.x}+{second_screen.y}")  # Move window

def main():
    observer = start_reloader() 
    root = tk.Tk()
    root.title("Cryptographic Hashing & Encryption Tool")
    root.geometry("600x400")
    root.resizable(False, False)
    app = CryptoTool(root)
    
     # Move to second screen if available
    move_to_second_screen(root)
    root.mainloop()

if __name__ == "__main__":
    main()
