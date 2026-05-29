from communication import speak, listen, acknowledgment
from brain import brain, testing_brain, image_recognition
import features
import time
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
                #decision = brain(command)
                decision = testing_brain(command)
                print(f"this is for debugging{decision}")
                action = decision.get("action")
                target = decision.get("target")
                if action == "get_weather":
                    speak(f"I am checking the weather for {target}")
                    fetched_weather = features.weather(target)
                    speak(fetched_weather)
                elif action == "play_youtube":
                    speak(f"playing {target} on youtube")
                    features.play_youtube(target)
                elif action == "search_youtube":
                    speak(f"searching youtube for {target}")
                    features.search_youtube(target)
                elif action == "open_app":
                    answer = features.open_app(target)
                    speak(answer)
                elif action == "get_time":
                    report = features.current_time()
                    speak(report)
                    print(report)
                elif action == "get_date":
                    report = features.current_date()
                    speak(report)
                    print(report)
                elif action == "analyze_screen":
                    speak("taking a look at your screen sir")
                    image_path = features.screenshot()
                    analysis = image_recognition(target, image_path)
                    speak(analysis)
                    print(analysis)
                    os.remove(image_path)
                elif action == "general_chat":
                    speak(target)
