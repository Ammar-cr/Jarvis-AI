import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
import speech_recognition as sr
import subprocess
import pygame
import time

pygame.mixer.init()
recognizer = sr.Recognizer()

def speak(Ptext):
    temp_dir = os.environ.get("TEMP")
    audio_file = os.path.join(temp_dir, "temp_response.mp3")
    voice = "en-US-JennyNeural"
    try:
        command = [
            "edge-tts",
            "--voice", voice,
            "--text", Ptext,
            "--write-media", audio_file
        ]
        subprocess.run(command)
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
        pygame.mixer.music.unload()
    except Exception as e:
        print(f"Error: {e}")

def listen():
    try:
        with sr.Microphone() as microphone:
            audio = recognizer.listen(microphone, timeout=5)
        print("recognizing...")
        command = recognizer.recognize_google(audio).lower()
        print(command)
        return command
    except:
        print(f"could not hear you")
        return ""

def acknowledgment():
    try:
        ding = pygame.mixer.Sound("ding.wav")
        ding.play()
    except Exception as e:
        print(f"Audio ux error: {e}")
if __name__ == "__main__":
    text = listen()
    speak(text)