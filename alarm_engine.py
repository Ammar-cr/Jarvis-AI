import time
import datetime
import threading
import os
import pygame
from pynput import keyboard
from utility import get_resource_path

pygame.mixer.init()


def alarm_monitor(alarm_time, audio_path):
    print(f"Alarm set for {alarm_time}")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")

        if current_time == alarm_time:
            print(f"ALARM RINGING FOR {alarm_time}!")

            safe_audio_path = get_resource_path(audio_path)

            if os.path.exists(safe_audio_path):
                pygame.mixer.music.load(safe_audio_path)
                pygame.mixer.music.play()
                print("Press ESC to stop the alarm.")

                def on_press(key):
                    if key == keyboard.Key.esc:
                        print("Silencing alarm.")
                        pygame.mixer.music.stop()
                        return False

                listener = keyboard.Listener(on_press=on_press)
                listener.start()

                while pygame.mixer.music.get_busy() and listener.is_alive():
                    time.sleep(0.1)

                listener.stop()

            else:
                print(f"Could not find the audio file: {safe_audio_path}")
            break

        time.sleep(1)


def set_alarm(time_str, audio_path="alarm.mp3"):
    try:
        alarm_thread = threading.Thread(target=alarm_monitor, args=(time_str, audio_path))
        alarm_thread.daemon = True
        alarm_thread.start()
        return f"Alarm successfully set for {time_str}"
    except Exception as e:
        print(f"[SYSTEM] Alarm Error: {e}")
        return "Sir, I encountered an error setting the internal alarm."