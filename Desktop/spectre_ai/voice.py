import speech_recognition as sr
import pyttsx3
import time
from config import WAKE_WORD

engine = pyttsx3.init()
recognizer = sr.Recognizer()

def speak(text):
    print("🤖 AI:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:
            print("🎤 Listening for command...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        command = recognizer.recognize_google(audio)
        print("👤 You said:", command)
        return command.lower()
    except sr.WaitTimeoutError:
        return ""
    except sr.RequestError as e:
        print("❌ Speech service error:", str(e))
        return ""
    except Exception as e:
        print("❌ Audio error:", str(e))
        return ""

def wait_for_wake():
    speak(f"Say '{WAKE_WORD.title()}' to activate. Listening continuously...")
    print("🔴 Waiting for wake word...")
    while True:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)
            text = recognizer.recognize_google(audio).lower()
            print("👂 Heard:", text)
            if WAKE_WORD in text:
                speak(f"{WAKE_WORD.title()} activated! Give command.")
                print("🟢 {WAKE_WORD.title()} ready!")
                return True
        except sr.WaitTimeoutError:
            continue
        except sr.RequestError as e:
            print("🌐 Check internet/Google Speech API:", str(e))
            time.sleep(2)
            continue
        except Exception as e:
            print("⚠️ Mic error, retrying:", str(e))
            time.sleep(1)
            continue
