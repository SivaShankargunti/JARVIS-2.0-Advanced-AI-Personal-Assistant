import speech_recognition as sr

recognizer = sr.Recognizer()

def listen_once(timeout=5, phrase_limit=10) -> str:
    """Listen from microphone and return transcribed text."""
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            return ""
        except sr.RequestError as e:
            return f"[Speech recognition error: {e}]"
