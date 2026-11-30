from saim.config import settings

class Voice:
    def __init__(self):
        self.recognizer = None
        self.microphone = None
        self.engine = None
        try:
            import pyttsx3
            self.engine = pyttsx3.init()
            self.engine.setProperty("rate", settings.tts_rate)
        except Exception:
            self.engine = None
        try:
            import speech_recognition as sr
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone
        except Exception:
            self.recognizer = None
            self.microphone = None

    @property
    def tts_available(self):
        return self.engine is not None

    def speak(self, text: str):
        if self.engine:
            self.engine.say(text)
            self.engine.runAndWait()

    def listen(self):
        if not self.recognizer or not self.microphone:
            print("Voice input isn't installed or available. Use text mode.")
            return ""
        import speech_recognition as sr
        try:
            with self.microphone() as source:
                print("Listening...")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=8, phrase_time_limit=20)
            return self.recognizer.recognize_google(audio)
        except sr.WaitTimeoutError:
            print("I didn't hear anything.")
        except sr.UnknownValueError:
            print("I couldn't understand that.")
        except sr.RequestError as exc:
            print(f"Speech recognition service error: {exc}")
        except Exception as exc:
            print(f"Microphone error: {exc}")
        return ""
