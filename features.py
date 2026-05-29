import webbrowser
import requests
import pywhatkit
import datetime
from PIL import ImageGrab
import os
from config import get_api_key
import path_scanner
from path_scanner import TARGET_PROGRAMS

app_registry = path_scanner.load_apps_registry()


def weather(city):
    api_key = get_api_key("weather_key")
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

def play_youtube(video_name):
    pywhatkit.playonyt(video_name)

def search_youtube(search_term):
    webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")

def open_app(app_name):

    print("\n--- DEBUG TRAP ---")
    print(f"Raw target from Gemini: >{app_name}<")  # The brackets will reveal hidden spaces
    print(f"Is it in the dictionary?: {app_name in TARGET_PROGRAMS}")
    print("------------------\n")

        # ... the rest of your normal function ...
    clean_app_name = app_name.lower().strip()
    exe_path = app_registry.get(clean_app_name)
    if exe_path:
        try:
            os.startfile(exe_path)
            return f"opening {clean_app_name}"
        except Exception as e:
            print(f"Error: {e}")
    else:
        try:
            os.startfile(f"{clean_app_name}.exe")
            return f"opening {clean_app_name}"
        except Exception as e:
            print(f"Error: {e}")

def current_time():
    now = datetime.datetime.now()
    human_readable = now.strftime("%I:%M %p")
    return f"Current time is {human_readable}"

def current_date():
    now = datetime.datetime.now()
    human_readable = now.strftime("%A, %B %d, %Y")
    return f"today is {human_readable}"

def screenshot():
    screenshot = ImageGrab.grab()
    temp_dir = os.environ.get("TEMP")
    file_path = os.path.join(temp_dir, "screenshot.png")
    screenshot.save(file_path)
    return file_path
