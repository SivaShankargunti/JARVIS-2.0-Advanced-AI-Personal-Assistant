import pyttsx3
import threading

def speak(text: str):
    """Convert text to speech."""
    print(f"🔊 Jarvis: {text}")
    try:
        engine = pyttsx3.init()
        engine.setProperty('rate', 175)
        engine.setProperty('volume', 1.0)
        voices = engine.getProperty('voices')
        for voice in voices:
            if 'male' in voice.name.lower() or 'david' in voice.name.lower():
                engine.setProperty('voice', voice.id)
                break
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        print(f"TTS error: {e}")

def speak_async(text: str):
    """Speak without blocking the main thread."""
    thread = threading.Thread(target=speak, args=(text,), daemon=True)
    thread.start()