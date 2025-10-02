"""
Sound Manager for Pomodoro Timer

This module handles audio notifications for session transitions
using pygame for sound playback.
"""

import pygame
import os
import sys
from typing import Optional


class SoundManager:
    """Manages sound effects for the Pomodoro timer"""
    
    def __init__(self):
        """Initialize the sound manager"""
        self.enabled = True
        self.volume = 0.7
        
        try:
            # Initialize pygame mixer
            pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
            self.sounds = self._load_sounds()
        except pygame.error as e:
            print(f"Warning: Could not initialize sound system: {e}")
            self.enabled = False
            self.sounds = {}
    
    def _load_sounds(self) -> dict:
        """Load sound files"""
        sounds = {}
        
        # Try to load custom sound files from sounds directory
        sounds_dir = os.path.join(os.path.dirname(__file__), '..', 'sounds')
        
        if os.path.exists(sounds_dir):
            # Load custom sounds if available
            session_complete_path = os.path.join(sounds_dir, 'session_complete.wav')
            if os.path.exists(session_complete_path):
                try:
                    sounds['session_complete'] = pygame.mixer.Sound(session_complete_path)
                except pygame.error:
                    pass
        
        # If no custom sounds, create simple beep sounds
        if not sounds:
            sounds = self._create_default_sounds()
        
        return sounds
    
    def _create_default_sounds(self) -> dict:
        """Create default sound effects programmatically"""
        sounds = {}
        
        try:
            # Create a simple beep sound for session completion
            # This creates a 440Hz tone for 0.5 seconds
            sample_rate = 22050
            duration = 0.5
            frequency = 440
            
            import numpy as np
            
            # Generate sine wave
            frames = int(duration * sample_rate)
            arr = np.zeros((frames, 2))
            
            for i in range(frames):
                wave = np.sin(2 * np.pi * frequency * i / sample_rate)
                # Apply fade in/out to avoid clicks
                if i < frames * 0.1:
                    wave *= i / (frames * 0.1)
                elif i > frames * 0.9:
                    wave *= (frames - i) / (frames * 0.1)
                
                arr[i][0] = wave * 32767  # Left channel
                arr[i][1] = wave * 32767  # Right channel
            
            # Convert to pygame sound
            sounds['session_complete'] = pygame.sndarray.make_sound(arr.astype(np.int16))
            
        except ImportError:
            # If numpy is not available, create a very basic sound
            print("Note: Installing numpy would enable better default sounds")
            # Create a very basic clicking sound as fallback
            try:
                # Create a short burst of white noise
                sample_rate = 22050
                duration = 0.2
                frames = int(duration * sample_rate)
                
                # Simple click sound
                arr = []
                for i in range(frames):
                    if i < frames // 10:
                        value = int(32767 * 0.3 * (1 - i / (frames // 10)))
                    else:
                        value = 0
                    arr.append([value, value])
                
                import array
                sound_array = array.array('h')
                for frame in arr:
                    sound_array.extend(frame)
                
                sounds['session_complete'] = pygame.sndarray.make_sound(sound_array)
                
            except Exception as e:
                print(f"Warning: Could not create default sounds: {e}")
        
        except Exception as e:
            print(f"Warning: Could not create default sounds: {e}")
        
        return sounds
    
    def play_session_complete(self):
        """Play session completion sound"""
        if self.enabled and 'session_complete' in self.sounds:
            try:
                sound = self.sounds['session_complete']
                sound.set_volume(self.volume)
                sound.play()
            except pygame.error as e:
                print(f"Warning: Could not play sound: {e}")
    
    def set_volume(self, volume: float):
        """Set the volume for all sounds (0.0 to 1.0)"""
        self.volume = max(0.0, min(1.0, volume))
    
    def toggle_enabled(self):
        """Toggle sound on/off"""
        self.enabled = not self.enabled
    
    def is_enabled(self) -> bool:
        """Check if sound is enabled"""
        return self.enabled
    
    def cleanup(self):
        """Clean up sound resources"""
        try:
            pygame.mixer.quit()
        except:
            pass


# Simple beep function for systems without pygame
def system_beep():
    """Fallback beep using system bell"""
    try:
        # Try to use system bell
        if sys.platform.startswith('win'):
            import winsound
            winsound.Beep(440, 500)  # 440Hz for 500ms
        else:
            # Unix/Linux/Mac
            print('\a', end='', flush=True)  # Terminal bell
    except:
        pass  # Silent failure if no sound available