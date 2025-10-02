#!/usr/bin/env python3
"""
Command-line Pomodoro Timer

A simple command-line version of the Pomodoro timer for systems without GUI support.

Usage:
    python cli.py

Controls:
    - Press Enter to start/pause
    - Type 'stop' to stop the timer
    - Type 'skip' to skip current session
    - Type 'reset' to reset everything
    - Type 'quit' to exit
"""

import sys
import os
import time
import threading
from datetime import datetime

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.timer import PomodoroTimer, SessionType, TimerState
from src.sounds import system_beep


class PomodoroCLI:
    """Command-line interface for the Pomodoro timer"""
    
    def __init__(self):
        self.timer = PomodoroTimer()
        self.timer.on_session_complete = self.on_session_complete
        self.running = True
        self.input_thread = None
        
    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def get_session_emoji(self, session_type):
        """Get emoji for session type"""
        if session_type == SessionType.WORK:
            return "🍅"
        elif session_type == SessionType.SHORT_BREAK:
            return "☕"
        else:  # LONG_BREAK
            return "🏖️"
    
    def get_session_name(self, session_type):
        """Get display name for session type"""
        if session_type == SessionType.WORK:
            return "WORK SESSION"
        elif session_type == SessionType.SHORT_BREAK:
            return "SHORT BREAK"
        else:  # LONG_BREAK
            return "LONG BREAK"
    
    def display_status(self):
        """Display current timer status"""
        info = self.timer.get_session_info()
        
        # Header
        print("\\n" + "=" * 50)
        print("🍅 POMODORO TIMER")
        print("=" * 50)
        
        # Current session
        emoji = self.get_session_emoji(info['current_session'])
        session_name = self.get_session_name(info['current_session'])
        print(f"{emoji} {session_name}")
        
        # Time display
        time_remaining = self.timer.format_time(info['time_remaining'])
        time_elapsed = self.timer.format_time(info['time_elapsed'])
        total_time = self.timer.format_time(info['session_duration'])
        
        print(f"\\n⏰ {time_remaining} remaining")
        print(f"📊 {time_elapsed} / {total_time}")
        
        # Progress bar
        progress = int(info['progress_percent'] / 5)  # Scale to 20 chars
        bar = "█" * progress + "░" * (20 - progress)
        print(f"[{bar}] {info['progress_percent']:.1f}%")
        
        # State
        state_icons = {
            TimerState.STOPPED: "⏸️",
            TimerState.RUNNING: "▶️",
            TimerState.PAUSED: "⏸️",
            TimerState.COMPLETED: "✅"
        }
        state_icon = state_icons.get(info['state'], "❓")
        print(f"\\n{state_icon} Status: {info['state'].value.upper()}")
        
        # Statistics
        print(f"\\n📈 Statistics:")
        print(f"   Work sessions completed: {info['sessions_completed']}")
        print(f"   Complete cycles: {info['cycles_completed']}")
        
        # Controls
        print("\\n🎮 Controls:")
        if info['state'] == TimerState.RUNNING:
            print("   [Enter] - Pause timer")
        else:
            print("   [Enter] - Start timer")
        print("   'stop' - Stop timer")
        print("   'skip' - Skip current session")
        print("   'reset' - Reset all statistics")
        print("   'quit' - Exit application")
        print("=" * 50)
    
    def on_session_complete(self, completed_session):
        """Handle session completion"""
        # Play system beep
        system_beep()
        
        session_name = self.get_session_name(completed_session)
        next_session = self.get_session_name(self.timer.current_session)
        
        print(f"\\n🎉 {session_name} COMPLETED!")
        print(f"Next: {next_session}")
        print("Press Enter to continue...")
    
    def start_input_thread(self):
        """Start the input handling thread"""
        self.input_thread = threading.Thread(target=self.handle_input, daemon=True)
        self.input_thread.start()
    
    def handle_input(self):
        """Handle user input in a separate thread"""
        while self.running:
            try:
                user_input = input().strip().lower()
                
                if user_input == '' or user_input == 'start' or user_input == 'pause':
                    # Toggle start/pause
                    if self.timer.state == TimerState.RUNNING:
                        self.timer.pause()
                        print("⏸️ Timer paused")
                    else:
                        self.timer.start()
                        print("▶️ Timer started")
                
                elif user_input == 'stop':
                    self.timer.stop()
                    print("⏹️ Timer stopped")
                
                elif user_input == 'skip':
                    if self.timer.state in [TimerState.RUNNING, TimerState.PAUSED]:
                        self.timer.skip_session()
                        print("⏭️ Session skipped")
                    else:
                        print("❌ No active session to skip")
                
                elif user_input == 'reset':
                    self.timer.reset()
                    print("🔄 Timer and statistics reset")
                
                elif user_input in ['quit', 'exit', 'q']:
                    self.running = False
                    print("👋 Goodbye!")
                    break
                
                else:
                    print(f"❓ Unknown command: '{user_input}'")
                
            except EOFError:
                # Handle Ctrl+D
                self.running = False
                break
            except KeyboardInterrupt:
                # Handle Ctrl+C
                self.running = False
                break
    
    def run(self):
        """Main application loop"""
        print("🍅 Welcome to Pomodoro Timer CLI!")
        print("Type 'quit' to exit at any time")
        
        self.start_input_thread()
        
        try:
            while self.running:
                self.clear_screen()
                self.display_status()
                
                # Update timer
                if self.timer.state == TimerState.RUNNING:
                    self.timer.tick()
                
                # Sleep briefly to avoid excessive CPU usage
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\\n\\n👋 Goodbye!")
        
        self.running = False


def main():
    """Main entry point"""
    try:
        cli = PomodoroCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\\n\\n👋 Goodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()