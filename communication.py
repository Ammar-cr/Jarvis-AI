import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
import speech_recognition as sr
import pygame
import time
import edge_tts
import asyncio
from utility import get_resource_path
import pyaudio
import numpy as np
from openwakeword.model import Model
from faster_whisper import WhisperModel
from piper.voice import PiperVoice
pygame.mixer.init()
recognizer = sr.Recognizer()
jarvis_model_path = get_resource_path("hey_jarvis_v0.1.onnx")
wake_model = Model(wakeword_models=[jarvis_model_path], inference_framework= "onnx")
whisper_model = WhisperModel("base.en", device="cpu", compute_type="int8")
def wait_for_wake_word():
    audio = pyaudio.PyAudio()
    mic_stream = audio.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1280)
    wake_model.reset()
    for _ in range(5):
        mic_stream.read(1280, exception_on_overflow=False )
    print("waiting for the wake command (Hey jarvis)...")
    try:
        while True:
            pcm = np.frombuffer(mic_stream.read(1280, exception_on_overflow= False), dtype=np.int16)
            prediction = wake_model.predict(pcm)
            for model_name, score in prediction.items():
                if score > 0.5:
                    return True
    finally:
        mic_stream.stop_stream()
        mic_stream.close()
        audio.terminate()

def speak(Ptext):
    temp_dir = os.environ.get("TEMP")
    unique_filename = f"temp_response_{int(time.time() * 1000)}.mp3"
    audio_file = os.path.join(temp_dir, unique_filename)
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
        pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        if os.path.exists(audio_file):
            try:
                os.remove(audio_file)
            except Exception:
                pass
    except Exception as e:
        print(f"Speech Error: {e}")

def listen():
    with sr.Microphone(sample_rate=16000) as microphone:
        try:
            audio = recognizer.listen(microphone, timeout=5, phrase_time_limit=15)
            print("recognizing...")
            raw_data = np.frombuffer(audio.get_raw_data(), dtype=np.int16)
            audio_np = raw_data.astype(np.float32) / 32768.0
            segments, info = whisper_model.transcribe(audio_np, beam_size=5)
            command = "".join([segment.text for segment in segments]).strip().lower()
            print(command)
            return command

        except sr.WaitTimeoutError:
            return ""
        except Exception as e:
            print(f"Listening Error: {e}")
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