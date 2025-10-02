"""
Pomodoro Timer GUI using tkinter

This module provides a graphical user interface for the Pomodoro timer
with a clean, modern design and intuitive controls.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from src.timer import PomodoroTimer, SessionType, TimerState
from src.sounds import SoundManager


class PomodoroGUI:
    """GUI for the Pomodoro Timer"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro Timer")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Initialize timer and sound manager
        self.timer = PomodoroTimer()
        self.sound_manager = SoundManager()
        
        # Set up timer callbacks
        self.timer.on_tick = self.on_timer_tick
        self.timer.on_session_complete = self.on_session_complete
        self.timer.on_state_change = self.on_state_change
        
        # GUI update flag
        self.updating = False
        self.timer_thread = None
        
        # Color scheme
        self.colors = {
            'work': '#e74c3c',        # Red for work sessions
            'short_break': '#27ae60',  # Green for short breaks
            'long_break': '#3498db',   # Blue for long breaks
            'background': '#ecf0f1',   # Light gray background
            'text': '#2c3e50',         # Dark blue-gray text
            'button': '#34495e',       # Dark gray buttons
            'button_text': '#ffffff'   # White button text
        }
        
        self.setup_ui()
        self.update_display()
        
        # Start the GUI update loop
        self.root.after(100, self.gui_update_loop)
    
    def setup_ui(self):
        """Set up the user interface"""
        self.root.configure(bg=self.colors['background'])
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Session type label
        self.session_label = tk.Label(
            main_frame,
            text="WORK SESSION",
            font=("Arial", 16, "bold"),
            bg=self.colors['background'],
            fg=self.colors['work']
        )
        self.session_label.pack(pady=(0, 20))
        
        # Timer display
        self.time_label = tk.Label(
            main_frame,
            text="25:00",
            font=("Arial", 48, "bold"),
            bg=self.colors['background'],
            fg=self.colors['text']
        )
        self.time_label.pack(pady=20)
        
        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            main_frame,
            variable=self.progress_var,
            maximum=100,
            length=300,
            mode='determinate'
        )
        self.progress_bar.pack(pady=20)
        
        # Control buttons frame
        button_frame = tk.Frame(main_frame, bg=self.colors['background'])
        button_frame.pack(pady=20)
        
        # Start/Pause button
        self.start_pause_button = tk.Button(
            button_frame,
            text="START",
            font=("Arial", 12, "bold"),
            bg=self.colors['button'],
            fg=self.colors['button_text'],
            width=10,
            height=2,
            command=self.toggle_timer,
            relief=tk.FLAT
        )
        self.start_pause_button.pack(side=tk.LEFT, padx=5)
        
        # Stop button
        self.stop_button = tk.Button(
            button_frame,
            text="STOP",
            font=("Arial", 12, "bold"),
            bg=self.colors['button'],
            fg=self.colors['button_text'],
            width=10,
            height=2,
            command=self.stop_timer,
            relief=tk.FLAT
        )
        self.stop_button.pack(side=tk.LEFT, padx=5)
        
        # Skip button
        self.skip_button = tk.Button(
            button_frame,
            text="SKIP",
            font=("Arial", 12, "bold"),
            bg=self.colors['button'],
            fg=self.colors['button_text'],
            width=10,
            height=2,
            command=self.skip_session,
            relief=tk.FLAT
        )
        self.skip_button.pack(side=tk.LEFT, padx=5)
        
        # Statistics frame
        stats_frame = tk.LabelFrame(
            main_frame,
            text="Statistics",
            font=("Arial", 12, "bold"),
            bg=self.colors['background'],
            fg=self.colors['text'],
            padx=10,
            pady=10
        )
        stats_frame.pack(pady=20, fill=tk.X)
        
        # Sessions completed
        self.sessions_label = tk.Label(
            stats_frame,
            text="Work Sessions: 0",
            font=("Arial", 11),
            bg=self.colors['background'],
            fg=self.colors['text']
        )
        self.sessions_label.pack()
        
        # Cycles completed
        self.cycles_label = tk.Label(
            stats_frame,
            text="Complete Cycles: 0",
            font=("Arial", 11),
            bg=self.colors['background'],
            fg=self.colors['text']
        )
        self.cycles_label.pack()
        
        # Settings frame
        settings_frame = tk.LabelFrame(
            main_frame,
            text="Quick Settings",
            font=("Arial", 12, "bold"),
            bg=self.colors['background'],
            fg=self.colors['text'],
            padx=10,
            pady=10
        )
        settings_frame.pack(pady=10, fill=tk.X)
        
        # Reset button
        reset_button = tk.Button(
            settings_frame,
            text="Reset All",
            font=("Arial", 10),
            bg=self.colors['button'],
            fg=self.colors['button_text'],
            command=self.reset_timer,
            relief=tk.FLAT
        )
        reset_button.pack(pady=5)
    
    def get_session_color(self, session_type):
        """Get the color for a session type"""
        if session_type == SessionType.WORK:
            return self.colors['work']
        elif session_type == SessionType.SHORT_BREAK:
            return self.colors['short_break']
        else:  # LONG_BREAK
            return self.colors['long_break']
    
    def get_session_text(self, session_type):
        """Get the display text for a session type"""
        if session_type == SessionType.WORK:
            return "WORK SESSION"
        elif session_type == SessionType.SHORT_BREAK:
            return "SHORT BREAK"
        else:  # LONG_BREAK
            return "LONG BREAK"
    
    def update_display(self):
        """Update the display with current timer information"""
        info = self.timer.get_session_info()
        
        # Update session label and color
        session_text = self.get_session_text(info['current_session'])
        session_color = self.get_session_color(info['current_session'])
        
        self.session_label.config(text=session_text, fg=session_color)
        
        # Update time display
        time_text = self.timer.format_time(info['time_remaining'])
        self.time_label.config(text=time_text)
        
        # Update progress bar
        self.progress_var.set(info['progress_percent'])
        
        # Update statistics
        self.sessions_label.config(text=f"Work Sessions: {info['sessions_completed']}")
        self.cycles_label.config(text=f"Complete Cycles: {info['cycles_completed']}")
        
        # Update button states
        if info['state'] == TimerState.RUNNING:
            self.start_pause_button.config(text="PAUSE")
        else:
            self.start_pause_button.config(text="START")
    
    def toggle_timer(self):
        """Toggle between start and pause"""
        if self.timer.state == TimerState.RUNNING:
            self.timer.pause()
        else:
            self.timer.start()
            if not self.timer_thread or not self.timer_thread.is_alive():
                self.start_timer_thread()
    
    def stop_timer(self):
        """Stop the timer"""
        self.timer.stop()
    
    def skip_session(self):
        """Skip the current session"""
        if self.timer.state in [TimerState.RUNNING, TimerState.PAUSED]:
            self.timer.skip_session()
    
    def reset_timer(self):
        """Reset the timer and statistics"""
        result = messagebox.askyesno(
            "Reset Timer",
            "Are you sure you want to reset the timer and all statistics?"
        )
        if result:
            self.timer.reset()
            self.update_display()
    
    def start_timer_thread(self):
        """Start the timer thread"""
        self.timer_thread = threading.Thread(target=self.timer_loop, daemon=True)
        self.timer_thread.start()
    
    def timer_loop(self):
        """Main timer loop (runs in separate thread)"""
        while self.timer.state == TimerState.RUNNING:
            self.timer.tick()
            time.sleep(0.1)  # Update every 100ms
    
    def gui_update_loop(self):
        """Regular GUI update loop"""
        self.update_display()
        self.root.after(100, self.gui_update_loop)  # Update every 100ms
    
    def on_timer_tick(self, remaining_seconds):
        """Callback for timer tick"""
        pass  # Display updates are handled by gui_update_loop
    
    def on_session_complete(self, completed_session):
        """Callback for session completion"""
        # Play completion sound
        self.sound_manager.play_session_complete()
        
        # Show notification
        session_name = self.get_session_text(completed_session)
        next_session = self.get_session_text(self.timer.current_session)
        
        messagebox.showinfo(
            "Session Complete!",
            f"{session_name} completed!\\n\\nNext: {next_session}"
        )
    
    def on_state_change(self, new_state):
        """Callback for state changes"""
        pass  # Handled by display updates
    
    def on_closing(self):
        """Handle window closing"""
        self.timer.stop()
        self.root.destroy()


def main():
    """Main function to run the Pomodoro timer GUI"""
    root = tk.Tk()
    app = PomodoroGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()