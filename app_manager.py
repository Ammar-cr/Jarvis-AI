import sys
import warnings
warnings.simplefilter("ignore", category=UserWarning)
sys.coinit_flags = 2
import webbrowser
import requests
import pywhatkit
import datetime
from PIL import ImageGrab
import os
from config import get_api_key
import path_scanner
from path_scanner import TARGET_PROGRAMS
import psutil
from pywinauto import Application
from pywinauto.keyboard import send_keys
import win32gui
import win32process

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

def focus_window(exe_name, app_name):
    try:
        send_keys('{VK_MENU}')
        target_pids = []
        for process in psutil.process_iter(['name', 'pid']):
            if process.info["name"] and process.info["name"].lower() == exe_name.lower():
                target_pids.append(process.info["pid"])
        if not target_pids:
            return False
        visible_pids = set()
        def enum_window_callback(hwnd, _):
            if win32gui.IsWindowVisible(hwnd) and win32gui.GetWindowText(hwnd):
                _,pid = win32process.GetWindowThreadProcessId(hwnd)
                visible_pids.add(pid)
            return True
        win32gui.EnumWindows(enum_window_callback, None)
        real_pids = [pid for pid in target_pids if pid in visible_pids]
        for pid in real_pids:
            try:
                app = Application(backend="uia").connect(process=pid, timeout=0.5)
                app.top_window().set_focus()
                print(f"Brought {app_name} to the front")
                return True
            except Exception:
                continue
        print(f"{app_name} is running in the background but has no visible window")
        return False
    except Exception as e:
        print(f"focus error: {e}")
        return False

def open_app(app_name):
    clean_app_name = app_name.lower().strip()
    exe_path = app_registry.get(clean_app_name)
    if exe_path:
        exe_name = os.path.basename(exe_path)
        if focus_window(exe_name, clean_app_name):
            return f"{clean_app_name} is already running Bringing it to the front"
        else:
            try:
                os.startfile(exe_path)
                return f"opening {clean_app_name}"
            except Exception as e:
                print(f"Error: {e}")
                return f"could not open {clean_app_name}"
    else:
        native_exe = TARGET_PROGRAMS.get(clean_app_name)
        target_file = native_exe if native_exe else f"{clean_app_name}.exe"
        if focus_window(target_file, clean_app_name):
            return f"{clean_app_name} is already running bringing it to the front"
        try:
            os.startfile(f"{target_file}.exe")
            return f"opening {clean_app_name}"
        except Exception as e:
            print(f"Error: {e}")
            return f"could not open {clean_app_name}"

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
