import speech_recognition as sr
import win32com.client

engine = win32com.client.Dispatch("SAPI.Spvoice")
recognizer = sr.Recognizer()
voices = engine.GetVoices()
engine.Voice = voices.item(2)

def speak(Ptext):
    engine.Speak(Ptext)
def listen():
    try:
        with sr.Microphone() as microphone:
            audio = recognizer.listen(microphone, timeout=5)
        print("recognizing...")
        command = recognizer.recognize_google(audio).lower()
        print(command)
        return command
    except Exception as e:
        print(f"Error: {e}")
        return ""
if __name__ == "__main__":
    text = listen()
    speak(text)