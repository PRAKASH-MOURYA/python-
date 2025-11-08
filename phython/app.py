from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import speech_recognition as sr
import webbrowser as web
import pyttsx3
import threading
import os

app = Flask(__name__)
CORS(app)

# Thread lock for pyttsx3 (prevents concurrent access)
tts_lock = threading.Lock()

# Chrome path
path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"

# Global variables for status
current_status = "Ready"
last_command = ""
is_listening = False

def speak(text):
    """Text to speech function - thread-safe"""
    try:
        with tts_lock:
            # Create a new engine instance for each call to avoid "run loop already started" error
            engine = pyttsx3.init("sapi5")
            voices = engine.getProperty("voices")
            if voices:
                engine.setProperty("voice", voices[0].id)
            engine.setProperty('rate', 150)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
    except Exception as e:
        print(f"TTS Error: {e}")
        # Continue without speaking if TTS fails

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get current status of the assistant"""
    return jsonify({
        'status': current_status,
        'last_command': last_command,
        'is_listening': is_listening
    })

@app.route('/api/listen', methods=['POST'])
def listen_command():
    """Listen for voice command"""
    global current_status, last_command, is_listening
    
    try:
        is_listening = True
        current_status = "Listening..."
        
        # Get microphone
        mic = sr.Microphone(device_index=1)
        r = sr.Recognizer()
        
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5)
            
            try:
                command = r.recognize_google(audio, language='en')
                last_command = command
                current_status = f"Heard: {command}"
                is_listening = False
                
                return jsonify({
                    'success': True,
                    'command': command,
                    'status': current_status
                })
            except sr.UnknownValueError:
                current_status = "Could not understand audio"
                is_listening = False
                return jsonify({
                    'success': False,
                    'error': 'Could not understand audio',
                    'status': current_status
                })
            except sr.RequestError as e:
                current_status = f"Error: {str(e)}"
                is_listening = False
                return jsonify({
                    'success': False,
                    'error': str(e),
                    'status': current_status
                })
    except Exception as e:
        is_listening = False
        current_status = f"Error: {str(e)}"
        return jsonify({
            'success': False,
            'error': str(e),
            'status': current_status
        })

@app.route('/api/search-video', methods=['POST'])
def search_video():
    """Search YouTube video"""
    global current_status
    
    try:
        data = request.json
        query = data.get('query', '')
        
        if not query:
            return jsonify({'success': False, 'error': 'No query provided'})
        
        current_status = f"Searching YouTube for: {query}"
        url = 'http://www.youtube.com/results?search_query=' + query
        web.get(path).open(url)
        
        speak("Opened Successfully")
        current_status = "Opened Successfully"
        
        return jsonify({
            'success': True,
            'message': 'Video search opened',
            'status': current_status
        })
    except Exception as e:
        current_status = f"Error: {str(e)}"
        return jsonify({
            'success': False,
            'error': str(e),
            'status': current_status
        })

@app.route('/api/search-web', methods=['POST'])
def search_web():
    """Search Google"""
    global current_status
    
    try:
        data = request.json
        query = data.get('query', '')
        
        if not query:
            return jsonify({'success': False, 'error': 'No query provided'})
        
        current_status = f"Searching Google for: {query}"
        url = 'https://www.google.com/search?q=' + query
        web.get(path).open(url)
        
        speak("Opened Successfully")
        current_status = "Opened Successfully"
        
        return jsonify({
            'success': True,
            'message': 'Web search opened',
            'status': current_status
        })
    except Exception as e:
        current_status = f"Error: {str(e)}"
        return jsonify({
            'success': False,
            'error': str(e),
            'status': current_status
        })

@app.route('/api/voice-command', methods=['POST'])
def voice_command():
    """Main voice command handler"""
    global current_status, last_command, is_listening
    
    try:
        is_listening = True
        current_status = "Listening for command..."
        
        mic = sr.Microphone(device_index=1)
        r = sr.Recognizer()
        
        with mic as source:
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5)
            
            try:
                command = r.recognize_google(audio, language='en').lower()
                last_command = command
                is_listening = False
                
                # Check for video command
                if "video" in command:
                    current_status = "Listening for video search..."
                    speak("Search your Video")
                    
                    # Listen for video query
                    r1 = sr.Recognizer()
                    with sr.Microphone(device_index=1) as source:
                        r1.adjust_for_ambient_noise(source, duration=1)
                        audio = r1.listen(source, timeout=5)
                        query = r1.recognize_google(audio, language='en')
                        
                        url = 'http://www.youtube.com/results?search_query=' + query
                        web.get(path).open(url)
                        speak("Opened Successfully")
                        current_status = f"Opened YouTube search: {query}"
                        
                        return jsonify({
                            'success': True,
                            'command': 'video',
                            'query': query,
                            'status': current_status
                        })
                
                # Check for search command
                elif "search" in command:
                    current_status = "Listening for web search..."
                    speak("Which Website Link you Want to Open?")
                    
                    # Listen for search query
                    r2 = sr.Recognizer()
                    with sr.Microphone(device_index=1) as source:
                        r2.adjust_for_ambient_noise(source, duration=1)
                        audio = r2.listen(source, timeout=5)
                        query = r2.recognize_google(audio, language='en')
                        
                        url = 'https://www.google.com/search?q=' + query
                        web.get(path).open(url)
                        speak("Opened Successfully")
                        current_status = f"Opened Google search: {query}"
                        
                        return jsonify({
                            'success': True,
                            'command': 'search',
                            'query': query,
                            'status': current_status
                        })
                else:
                    current_status = f"Command not recognized: {command}"
                    return jsonify({
                        'success': False,
                        'command': command,
                        'error': 'Command not recognized. Say "video" or "search"',
                        'status': current_status
                    })
                    
            except sr.UnknownValueError:
                is_listening = False
                current_status = "Could not understand audio"
                return jsonify({
                    'success': False,
                    'error': 'Could not understand audio',
                    'status': current_status
                })
            except sr.RequestError as e:
                is_listening = False
                current_status = f"Error: {str(e)}"
                return jsonify({
                    'success': False,
                    'error': str(e),
                    'status': current_status
                })
                
    except Exception as e:
        is_listening = False
        current_status = f"Error: {str(e)}"
        return jsonify({
            'success': False,
            'error': str(e),
            'status': current_status
        })

if __name__ == '__main__':
    print("Starting Google Assistant Web Interface...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

