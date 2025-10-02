# 🍅 Pomodoro Timer

A simple and effective Pomodoro timer application to help you stay focused and productive. Built with Python, featuring both a graphical interface and command-line version.

## Features

- ⏰ **Traditional Pomodoro Timing**: 25-minute work sessions, 5-minute short breaks, 15-minute long breaks
- 🎨 **Clean GUI Interface**: Modern, intuitive design with visual progress tracking
- 📱 **Command-Line Version**: Perfect for servers or minimal environments
- 🔊 **Audio Notifications**: Sound alerts for session transitions
- 📊 **Progress Tracking**: Keep track of completed sessions and cycles
- ⚙️ **Customizable**: Easy to modify timing settings
- 🔄 **Session Management**: Start, pause, stop, skip, and reset functionality

## The Pomodoro Technique

The Pomodoro Technique is a time management method developed by Francesco Cirillo:

1. **Work** for 25 minutes (one "pomodoro")
2. Take a **5-minute break**
3. After 4 work sessions, take a **15-minute long break**
4. **Repeat** the cycle

This technique helps maintain focus, prevents burnout, and improves productivity by breaking work into manageable intervals.

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd pomodora_timer
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Graphical Interface (Recommended)

Run the GUI version with:
```bash
python main.py
```

**Controls**:
- **START**: Begin the current session
- **PAUSE**: Pause the timer (can be resumed)
- **STOP**: Stop the timer and reset the current session
- **SKIP**: Skip to the next session
- **Reset All**: Reset timer and all statistics

### Command-Line Interface

For systems without GUI support or when you prefer the terminal:
```bash
python cli.py
```

**Controls**:
- **Enter**: Start/pause the timer
- **stop**: Stop the current session
- **skip**: Skip to the next session  
- **reset**: Reset timer and statistics
- **quit**: Exit the application

## Project Structure

```
pomodora_timer/
├── main.py              # GUI application entry point
├── cli.py               # Command-line application entry point
├── requirements.txt     # Python dependencies
├── src/                 # Source code
│   ├── __init__.py
│   ├── timer.py         # Core Pomodoro timer logic
│   ├── gui.py           # GUI interface using tkinter
│   └── sounds.py        # Sound notification management
├── sounds/              # Custom sound files (optional)
│   └── README.md        # Instructions for custom sounds
├── venv/                # Virtual environment (created during setup)
└── README.md            # This file
```

## Customization

### Timing Settings

You can modify the default timing by editing the `PomodoroTimer` initialization in `main.py` or `cli.py`:

```python
timer = PomodoroTimer(
    work_duration=25,          # Work session length in minutes
    short_break_duration=5,    # Short break length in minutes  
    long_break_duration=15,    # Long break length in minutes
    sessions_until_long_break=4 # Work sessions before long break
)
```

### Custom Sounds

Place your custom sound files in the `sounds/` directory:
- `session_complete.wav` - Played when any session completes

If no custom sounds are provided, the application will generate simple beep sounds automatically.

### GUI Colors

You can customize the color scheme by modifying the `colors` dictionary in `src/gui.py`:

```python
self.colors = {
    'work': '#e74c3c',        # Red for work sessions
    'short_break': '#27ae60',  # Green for short breaks  
    'long_break': '#3498db',   # Blue for long breaks
    'background': '#ecf0f1',   # Light gray background
    'text': '#2c3e50',         # Dark blue-gray text
    'button': '#34495e',       # Dark gray buttons
    'button_text': '#ffffff'   # White button text
}
```

## Development

### Running Tests

Test the core timer functionality:
```bash
python -c "
from src.timer import PomodoroTimer
timer = PomodoroTimer(work_duration=1)  # 1-minute test session
timer.start()
print('Timer started successfully!')
"
```

### Adding Features

The modular design makes it easy to extend:

- **Core Logic**: Modify `src/timer.py` for timing behavior
- **GUI Interface**: Update `src/gui.py` for visual changes
- **Sound System**: Enhance `src/sounds.py` for audio features
- **CLI Interface**: Extend `cli.py` for command-line features

## Dependencies

- **pygame** (2.5.2): Used for audio notifications
- **tkinter**: GUI framework (included with Python)

## Troubleshooting

### No Sound

If you don't hear audio notifications:
1. Check if pygame installed correctly: `python -c "import pygame; print('OK')"`
2. Verify your system audio is working
3. Try placing a custom `session_complete.wav` file in the `sounds/` directory

### GUI Won't Start

If the graphical interface doesn't start:
1. Make sure you're in a graphical environment (not SSH without X11)
2. Try the command-line version: `python cli.py`
3. Check if tkinter is available: `python -c "import tkinter; print('OK')"`

### Import Errors

If you get import errors:
1. Make sure you're in the virtual environment: `source venv/bin/activate`
2. Verify all dependencies are installed: `pip install -r requirements.txt`
3. Run from the project root directory

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Francesco Cirillo for developing the Pomodoro Technique
- The Python community for excellent libraries and tools
- Contributors and users who provide feedback and improvements

---

**Happy Productivity! 🍅**