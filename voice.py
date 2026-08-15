import speech_recognition as sr
import threading


class VoiceController:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.command = None
        self.running = True

    def listen(self):

        with sr.Microphone() as source:

            print("🎤 Voice Controller Started")
            print("Say: blue, green, red, yellow, eraser, draw, clear, save")

            # Reduce ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

            while self.running:

                try:
                    audio = self.recognizer.listen(
                        source,
                        timeout=2,
                        phrase_time_limit=3
                    )

                    text = self.recognizer.recognize_google(audio).lower()

                    print("Heard:", text)

                    self.command = text

                except sr.WaitTimeoutError:
                    continue

                except sr.UnknownValueError:
                    continue

                except sr.RequestError as e:
                    print("Speech Recognition Error:", e)

                except Exception as e:
                    print("Voice Error:", e)

    def start(self):
        threading.Thread(
            target=self.listen,
            daemon=True
        ).start()

    def get_command(self):
        cmd = self.command
        self.command = None
        return cmd