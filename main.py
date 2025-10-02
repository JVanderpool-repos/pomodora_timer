#!/usr/bin/env python3
"""
Pomodoro Timer Application

A simple and effective Pomodoro timer to help you stay focused and productive.

Usage:
    python main.py

Features:
- Traditional Pomodoro timing (25min work, 5min break, 15min long break)
- Visual progress tracking
- Audio notifications
- Session statistics
- Clean, intuitive interface

The Pomodoro Technique:
1. Work for 25 minutes
2. Take a 5-minute break
3. After 4 work sessions, take a 15-minute long break
4. Repeat the cycle

Author: Your Pomodoro Timer
License: MIT
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox

# Add the src directory to the Python path
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

try:
    from gui import PomodoroGUI
except ImportError as e:
    print(f"Warning: GUI module not available: {e}")
    PomodoroGUI = None


def check_dependencies():
    """Check if all required dependencies are available"""
    missing_deps = []
    
    try:
        import pygame
    except ImportError:
        missing_deps.append("pygame")
    
    if missing_deps:
        print("Missing required dependencies:")
        for dep in missing_deps:
            print(f"  - {dep}")
        print("\\nInstall them with:")
        print(f"pip install {' '.join(missing_deps)}")
        return False
    
    return True


def check_display():
    """Check if GUI display is available"""
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide the window immediately
        root.destroy()
        return True
    except Exception:
        return False


def main():
    """Main entry point for the Pomodoro Timer application"""
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check if we can run GUI
    if not check_display():
        print("⚠️  No display available for GUI.")
        print("🖥️  Falling back to command-line interface...")
        print("💡 To use GUI version, run in an environment with display support.")
        print()
        
        # Import and run CLI version
        try:
            # Import CLI from the root directory
            import importlib.util
            cli_path = os.path.join(os.path.dirname(__file__), 'cli.py')
            spec = importlib.util.spec_from_file_location("cli", cli_path)
            cli_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(cli_module)
            
            cli = cli_module.PomodoroCLI()
            cli.run()
            return
        except Exception as cli_error:
            print(f"❌ Could not start CLI version: {cli_error}")
            print("💡 Try running: python cli.py")
            sys.exit(1)
    
    try:
        # Create the main window
        root = tk.Tk()
        
        # Create and run the application
        app = PomodoroGUI(root)
        
        # Set up proper window closing
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Start the GUI main loop
        root.mainloop()
        
    except KeyboardInterrupt:
        print("\\nApplication interrupted by user")
        sys.exit(0)
    except Exception as e:
        error_msg = f"An unexpected error occurred: {e}"
        print(error_msg)
        
        # Show error dialog if tkinter is available
        try:
            root = tk.Tk()
            root.withdraw()  # Hide the main window
            messagebox.showerror("Error", error_msg)
        except:
            pass  # If tkinter fails, just print the error
        
        sys.exit(1)


if __name__ == "__main__":
    print("=" * 50)
    print("🍅 POMODORO TIMER")
    print("=" * 50)
    print("Starting Pomodoro Timer...")
    print("Press Ctrl+C to quit at any time")
    print("=" * 50)
    
    main()