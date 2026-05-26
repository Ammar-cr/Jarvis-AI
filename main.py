import speech_recognition as sr
import webbrowser
import win32com.client
import requests
from google import genai
from google.genai import types
import json
import pywhatkit

engine = win32com.client.Dispatch("SAPI.Spvoice")
recognizer = sr.Recognizer()
client = genai.Client(api_key="AIzaSyC9KfcGwmsKqsXyxiZvFC-0VfUWFH4wRHQ")

def brain(Pcommand):
    prompt = f"""
    You are Jarvis, a highly efficient AI assistant.
    Read the user's input and decide what action they want to take.
    You must ONLY reply in valid JSON format. Do not add markdown formatting or extra text.
    
    Choose ONE of these actions:
    1. "get_weather" (if they ask about weather, rain, temperature)
    2. "play_youtube" (if they explicitly ask to play a video/song on youtube)
    3. "search_youtube" (if they ask to search youtube for something)
    4. "general_chat" (if they are just talking to you, asking a question, or greeting you)
    
    Format your reply exactly like this:
    {{"action": "chosen_action", "target": "the_city_or_search_term_or_your_reply"}}
    """
    try:
        brain_config = types.GenerateContentConfig(system_instruction= prompt, response_mime_type= "application/json")
        response = client.models.generate_content(model = "gemini-2.5-flash", contents= Pcommand, config=brain_config)

        final_decision = json.loads(response.text)
        return final_decision

    except Exception as e:
        print(f"Error: {e}")
        return {"action": "general_chat", "target": "I am sorry i am having some issues right now"}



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
def weather(city):
    api_key = "89b21fe8459662306c84040ade615961"
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        response = requests.get(base_url)
        data = response.json()
        if data["cod"] == 200:
            temprature = data["main"]["temp"]
            description = data["weather"][0]["description"]
            return f"the current temperature in {city} is {int(temprature)} degrees with {description}"
        else:
            return "sorry i could not find the weather for that city"
    except Exception as e:
        print(f"Error: {e}")
        return "i am having trouble connecting to weather server right now"



if __name__ == '__main__':
    print("jarvis is online and at your service")
    speak("Jarvis is online and at your service")
    while True:
        print("waiting for the wake command (jarvis)...")
        word = listen()
        if "jarvis" in word:
            speak("Yes sir")
            print("jarvis is waiting for your command")
            command = listen()
            if "bye" in command:
                speak("have a good day sir")
                print("jarvis is now going to sleep")
                break
            elif command and len(command) > 3:
                print("Working on your command")
                decision = brain(command)
                print(f"this is for debugging{decision}")
                action = decision.get("action")
                target = decision.get("target")

                if action == "get_weather":
                    speak(f"I am checking the weather for {target}")
                    fetched_weather = weather(target)
                    speak(fetched_weather)
                elif action == "play_youtube":
                    speak(f"playing {target} on youtube")
                    pywhatkit.playonyt(target)
                elif action == "search_youtube":
                    speak(f"searching youtube for {target}")
                    webbrowser.open(f"https://www.youtube.com/results?search_query={target}")
                elif action == "general_chat":
                    speak(target)



