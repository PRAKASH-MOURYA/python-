# Google Assistant - Voice Control Web Interface

A modern web-based interface for your voice-controlled Google Assistant that can search YouTube videos and perform web searches using voice commands.

## Features

- 🎤 **Voice Commands**: Say "Video" to search YouTube or "Search" to search Google
- 🎨 **Modern UI**: Beautiful, responsive web interface with smooth animations
- ⌨️ **Manual Search**: Type queries directly if you prefer not to use voice
- 📊 **Real-time Status**: See what the assistant is doing in real-time
- 🔔 **Notifications**: Get feedback on all actions

## Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Note**: You may need to install PyAudio separately:
   - **Windows**: Download the appropriate wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install:
     ```bash
     pip install PyAudio-0.2.14-cp39-cp39-win_amd64.whl
     ```
   - **Linux**: 
     ```bash
     sudo apt-get install portaudio19-dev python3-pyaudio
     ```
   - **macOS**:
     ```bash
     brew install portaudio
     pip install pyaudio
     ```

## Configuration

Before running, make sure to update the Chrome path in `app.py` if your Chrome installation is in a different location:

```python
path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"
```

Also, check your microphone device index. The default is set to `device_index=1`. You may need to change this based on your system:

```python
mic = sr.Microphone(device_index=1)  # Change this if needed
```

To find your microphone device index, you can run:
```python
import speech_recognition as sr
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f"Device {index}: {name}")
```

## Usage

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Open your browser:**
   Navigate to `http://localhost:5000`

3. **Use the interface:**
   - Click "Start Listening" and say "Video" or "Search"
   - Or use the manual search boxes to type your queries
   - Watch the status indicator for real-time feedback

## Voice Commands

- **"Video"**: Opens YouTube search. The assistant will then ask you what video to search for.
- **"Search"**: Opens Google search. The assistant will then ask you what to search for.

## Project Structure

```
.
├── app.py              # Flask backend server
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Main HTML template
└── static/
    ├── style.css      # Styling
    └── script.js      # Frontend JavaScript
```

## Troubleshooting

- **Microphone not working**: Check your microphone permissions and device index
- **Chrome not opening**: Verify the Chrome path in `app.py`
- **Speech recognition errors**: Make sure you have an internet connection (Google Speech Recognition requires it)
- **Port already in use**: Change the port in `app.py` from 5000 to another port

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: pyttsx3

## License

This project is open source and available for personal use.



