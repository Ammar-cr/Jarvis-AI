import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
import speech_recognition as sr
import pygame
import time
import edge_tts
import asyncio
from utility import get_resource_path
pygame.mixer.init()
recognizer = sr.Recognizer()

def speak(Ptext):
    temp_dir = os.environ.get("TEMP")
    audio_file = os.path.join(temp_dir, "temp_response.mp3")
    voice = "en-US-JennyNeural"
    try:
        async def _generate_audio():
            communicate = edge_tts.Communicate(Ptext, voice)
            await communicate.save(audio_file)
        asyncio.run(_generate_audio())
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
        safe_ding_path = get_resource_path("ding.wav")
        ding = pygame.mixer.Sound(safe_ding_path)
        ding.play()
    except Exception as e:
        print(f"Audio ux error: {e}")
if __name__ == "__main__":
    text = listen()
    speak(text)