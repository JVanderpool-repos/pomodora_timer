"""
Pomodoro Timer Core Logic

This module implements the core functionality of a Pomodoro timer,
including work sessions, breaks, and session tracking.
"""

import time
from enum import Enum
from datetime import datetime, timedelta
from typing import Callable, Optional


class SessionType(Enum):
    """Types of Pomodoro sessions"""
    WORK = "work"
    SHORT_BREAK = "short_break"
    LONG_BREAK = "long_break"


class TimerState(Enum):
    """Timer states"""
    STOPPED = "stopped"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"


class PomodoroTimer:
    """
    Core Pomodoro Timer implementation
    
    Default settings follow the traditional Pomodoro Technique:
    - 25 minutes work sessions
    - 5 minutes short breaks
    - 15 minutes long breaks (after 4 work sessions)
    """
    
    def __init__(self, 
                 work_duration: int = 25,
                 short_break_duration: int = 5,
                 long_break_duration: int = 15,
                 sessions_until_long_break: int = 4):
        """
        Initialize the Pomodoro timer
        
        Args:
            work_duration: Duration of work sessions in minutes
            short_break_duration: Duration of short breaks in minutes
            long_break_duration: Duration of long breaks in minutes
            sessions_until_long_break: Number of work sessions before long break
        """
        self.work_duration = work_duration * 60  # Convert to seconds
        self.short_break_duration = short_break_duration * 60
        self.long_break_duration = long_break_duration * 60
        self.sessions_until_long_break = sessions_until_long_break
        
        # Timer state
        self.state = TimerState.STOPPED
        self.current_session = SessionType.WORK
        self.sessions_completed = 0
        self.cycles_completed = 0  # Full cycles (work + break)
        
        # Time tracking
        self.session_start_time = None
        self.total_elapsed = 0
        self.pause_start_time = None
        self.paused_duration = 0
        
        # Callbacks for UI updates
        self.on_tick: Optional[Callable[[int], None]] = None
        self.on_session_complete: Optional[Callable[[SessionType], None]] = None
        self.on_state_change: Optional[Callable[[TimerState], None]] = None
    
    def get_current_session_duration(self) -> int:
        """Get the duration of the current session in seconds"""
        if self.current_session == SessionType.WORK:
            return self.work_duration
        elif self.current_session == SessionType.SHORT_BREAK:
            return self.short_break_duration
        else:  # LONG_BREAK
            return self.long_break_duration
    
    def get_time_remaining(self) -> int:
        """Get the time remaining in the current session in seconds"""
        if self.state == TimerState.STOPPED:
            return self.get_current_session_duration()
        
        if self.state == TimerState.PAUSED:
            elapsed = self.total_elapsed
        else:
            elapsed = self.total_elapsed + (time.time() - self.session_start_time)
        
        session_duration = self.get_current_session_duration()
        remaining = max(0, session_duration - elapsed)
        return int(remaining)
    
    def get_time_elapsed(self) -> int:
        """Get the time elapsed in the current session in seconds"""
        session_duration = self.get_current_session_duration()
        return session_duration - self.get_time_remaining()
    
    def start(self):
        """Start or resume the timer"""
        if self.state == TimerState.PAUSED:
            # Resume from pause
            self.paused_duration += time.time() - self.pause_start_time
            self.session_start_time = time.time() - self.total_elapsed
        else:
            # Start new session
            self.session_start_time = time.time()
            self.total_elapsed = 0
            self.paused_duration = 0
        
        self.state = TimerState.RUNNING
        if self.on_state_change:
            self.on_state_change(self.state)
    
    def pause(self):
        """Pause the timer"""
        if self.state == TimerState.RUNNING:
            self.state = TimerState.PAUSED
            self.pause_start_time = time.time()
            self.total_elapsed += time.time() - self.session_start_time
            
            if self.on_state_change:
                self.on_state_change(self.state)
    
    def stop(self):
        """Stop the timer and reset"""
        self.state = TimerState.STOPPED
        self.total_elapsed = 0
        self.paused_duration = 0
        self.session_start_time = None
        
        if self.on_state_change:
            self.on_state_change(self.state)
    
    def reset(self):
        """Reset the timer and session tracking"""
        self.stop()
        self.current_session = SessionType.WORK
        self.sessions_completed = 0
        self.cycles_completed = 0
    
    def tick(self):
        """
        Update the timer (call this regularly from the main loop)
        Returns True if the session is complete
        """
        if self.state != TimerState.RUNNING:
            return False
        
        remaining = self.get_time_remaining()
        
        # Call the tick callback if registered
        if self.on_tick:
            self.on_tick(remaining)
        
        # Check if session is complete
        if remaining <= 0:
            self._complete_session()
            return True
        
        return False
    
    def _complete_session(self):
        """Handle session completion"""
        self.state = TimerState.COMPLETED
        completed_session = self.current_session
        
        # Update session counts
        if self.current_session == SessionType.WORK:
            self.sessions_completed += 1
        
        # Determine next session
        if self.current_session == SessionType.WORK:
            if self.sessions_completed % self.sessions_until_long_break == 0:
                self.current_session = SessionType.LONG_BREAK
                self.cycles_completed += 1
            else:
                self.current_session = SessionType.SHORT_BREAK
        else:
            # After any break, return to work
            self.current_session = SessionType.WORK
        
        # Call completion callback
        if self.on_session_complete:
            self.on_session_complete(completed_session)
        
        # Reset timer for next session
        self.stop()
    
    def skip_session(self):
        """Skip the current session and move to the next"""
        if self.state in [TimerState.RUNNING, TimerState.PAUSED]:
            self._complete_session()
    
    def get_session_info(self) -> dict:
        """Get information about the current session and progress"""
        return {
            'current_session': self.current_session,
            'state': self.state,
            'time_remaining': self.get_time_remaining(),
            'time_elapsed': self.get_time_elapsed(),
            'session_duration': self.get_current_session_duration(),
            'sessions_completed': self.sessions_completed,
            'cycles_completed': self.cycles_completed,
            'progress_percent': (self.get_time_elapsed() / self.get_current_session_duration()) * 100
        }
    
    @staticmethod
    def format_time(seconds: int) -> str:
        """Format seconds as MM:SS"""
        minutes = seconds // 60
        seconds = seconds % 60
        return f"{minutes:02d}:{seconds:02d}"