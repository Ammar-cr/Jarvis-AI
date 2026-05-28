import webbrowser
import requests
import pywhatkit
import subprocess
import datetime
from PIL import ImageGrab
import os
import config
from config import get_api_key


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
    executables = {
        "calculator" : "calc.exe",
        "notepad" : "notepad.exe",
        "command prompt" : "cmd.exe",
        "google chrome" : "chrome.exe",
        "file explorer" : "explorer.exe",
        "snipping tools" : "snippingtool.exe",
        "spotify" : "spotify.exe"

    }
    if app_name in executables.keys():
        if "command prompt" == app_name:
            subprocess.Popen([executables[app_name]],creationflags= subprocess.CREATE_NEW_CONSOLE)
        else:
            subprocess.Popen([executables[app_name]])
        return f"opening {app_name}"
    else:
        return f"I dont have the system path for {app_name} yet."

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
