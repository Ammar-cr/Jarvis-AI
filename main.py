import system_controls
from communication import speak, listen, acknowledgment
from brain import brain, testing_brain, image_recognition
import alarm_engine
import app_manager
import os
if __name__ == '__main__':
    print("jarvis is online and at your service")
    speak("Jarvis is online and at your service")
    while True:
        print("waiting for the wake command (jarvis)...")
        word = listen()
        if "jarvis" in word:
            acknowledgment()
            speak("Yes sir")
            while True:
                print("jarvis is waiting for your command")
                command = listen()
                acknowledgment()
                if "bye" in command:
                    speak("have a good day sir")
                    print("jarvis is now going to sleep")
                    exit()
                if not command or len(command) <= 3:
                    print("No command detected going in standby mode")
                    break
                print("Working on your command")
                decision = brain(command)
                #decision = testing_brain(command)
                print(f"this is for debugging{decision}")
                action = decision.get("action")
                target = decision.get("target")
                if action == "get_weather":
                    speak(f"I am checking the weather for {target}")
                    fetched_weather = app_manager.weather(target)
                    speak(fetched_weather)
                elif action == "play_youtube":
                    speak(f"playing {target} on youtube")
                    app_manager.play_youtube(target)
                elif action == "search_youtube":
                    speak(f"searching youtube for {target}")
                    app_manager.search_youtube(target)
                elif action == "open_app":
                    answer = app_manager.open_app(target)
                    speak(answer)
                elif action == "get_time":
                    report = app_manager.current_time()
                    speak(report)
                    print(report)
                elif action == "get_date":
                    report = app_manager.current_date()
                    speak(report)
                    print(report)
                elif action == "analyze_screen":
                    speak("taking a look at your screen sir")
                    image_path = app_manager.screenshot()
                    analysis = image_recognition(target, image_path)
                    speak(analysis)
                    print(analysis)
                    os.remove(image_path)
                elif action == "lock_pc":
                    result = system_controls.lock_pc()
                    speak(result)
                elif action == "set_volume":
                    result = system_controls.set_volume(target)
                    speak(result)
                elif action == "set_brightness":
                    result = system_controls.set_brightness(target)
                    speak(result)
                elif action == "set_alarm":
                    result = alarm_engine.set_alarm(target)
                    speak(result)
                elif action == "general_chat":
                    speak(target)
