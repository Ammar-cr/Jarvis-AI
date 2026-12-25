import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "1"
import speech_recognition as sr
import pygame
import pyaudio
import numpy as np
from openwakeword.model import Model
from faster_whisper import WhisperModel
from kokoro_onnx import Kokoro
from utility import get_resource_path

pygame.mixer.init()
recognizer = sr.Recognizer()

print("Loading Wake Word model...")
jarvis_model_path = get_resource_path("hey_jarvis_v0.1.onnx")
wake_model = Model(wakeword_models=[jarvis_model_path], inference_framework="onnx")

print("Loading Whisper STT...")
whisper_model = WhisperModel(
    get_resource_path("whisper-small"), device="cpu", compute_type="int8"
)

print("Loading Kokoro TTS...")
kokoro_model = Kokoro(
    get_resource_path("kokoro-v1.0.onnx"),
    get_resource_path("voices-v1.0.bin")
)


def wait_for_wake_word():
    audio = pyaudio.PyAudio()
    mic_stream = audio.open(
        format=pyaudio.paInt16,
        channels=1,
        rate=16000,
        input=True,
        frames_per_buffer=1280
    )
    wake_model.reset()
    for _ in range(5):
        mic_stream.read(1280, exception_on_overflow=False)
    print("waiting for the wake command (Hey jarvis)...")
    try:
        while True:
            pcm = np.frombuffer(
                mic_stream.read(1280, exception_on_overflow=False),
                dtype=np.int16
            )
            prediction = wake_model.predict(pcm)
            for model_name, score in prediction.items():
                if score > 0.5:
                    return True
    finally:
        mic_stream.stop_stream()
        mic_stream.close()
        audio.terminate()


def speak(Ptext):
    if not Ptext or not Ptext.strip():
        return
    try:
        samples, sample_rate = kokoro_model.create(
            Ptext, voice="bm_george", speed=1.0, lang="en-gb"
        )
        clipped = np.clip(samples, -1.0, 1.0)
        pcm_bytes = (clipped * 32767).astype(np.int16).tobytes()

        audio = pyaudio.PyAudio()
        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=sample_rate,
            output=True
        )
        try:
            stream.write(pcm_bytes)
        finally:
            stream.stop_stream()
            stream.close()
            audio.terminate()
    except Exception as e:
        print(f"Speech Error: {e}")


def listen():
    with sr.Microphone(sample_rate=16000) as microphone:
        try:
            audio = recognizer.listen(microphone, timeout=5, phrase_time_limit=15)
            print("recognizing...")
            raw_data = np.frombuffer(audio.get_raw_data(), dtype=np.int16)
            audio_np = raw_data.astype(np.float32) / 32768.0
            segments, info = whisper_model.transcribe(audio_np, beam_size=5, language="en", vad_filter=True)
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
    speak("Jarvis voice systems are now completely offline and ready, sir.")