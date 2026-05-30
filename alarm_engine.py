import time
import datetime
import threading
import os
import pygame
from pynput import keyboard  # NEW: The modern input bridge

pygame.mixer.init()


def alarm_monitor(alarm_time, audio_path):
    print(f"[SYSTEM] Alarm set for {alarm_time}. Running in background...")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")

        if current_time == alarm_time:
            print(f"\n[SYSTEM] ALARM RINGING FOR {alarm_time}!")

            if os.path.exists(audio_path):
                pygame.mixer.music.load(audio_path)
                pygame.mixer.music.play()
                print("[SYSTEM] Audio playing. Press F9 to stop the alarm.")

                # --- THE PYNPUT KILL SWITCH ---
                def on_press(key):
                    # Listen specifically for the F9 key
                    if key == keyboard.Key.esc:
                        print("\n[SYSTEM] KILL SWITCH ENGAGED. Silencing alarm.")
                        pygame.mixer.music.stop()
                        return False  # Returning False automatically kills the listener

                # Start the background keyboard listener
                listener = keyboard.Listener(on_press=on_press)
                listener.start()

                # Keep the thread alive while music plays AND the listener hasn't been killed
                while pygame.mixer.music.get_busy() and listener.is_alive():
                    time.sleep(0.1)

                # Cleanup just to be safe
                listener.stop()
                # ------------------------------

            else:
                print(f"[SYSTEM] Could not find the audio file: {audio_path}")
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