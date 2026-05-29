import os
import json
CONFIG_FILE = "config.json"

def get_api_key(pAPI):
    if not os.path.exists(CONFIG_FILE):
        print("---SYSTEM INITIALIZATION---")
        print("Jarvis requires a google gemini API key and open weather map API key")
        gemini_key = input("Enter your google gemini API key: ")
        weather_key = input("Enter your weather map API key: ")
        with open(CONFIG_FILE,"w") as f:
            json.dump({"gemini_key":gemini_key,"weather_key":weather_key},f)
            print("---JARVIS IS READY TO OPERATE---")
    with open(CONFIG_FILE,"r") as f:
        config = json.load(f)
        if pAPI == "gemini_key":
            return config.get("gemini_key")
        elif pAPI == "weather_key":
            return config.get("weather_key")