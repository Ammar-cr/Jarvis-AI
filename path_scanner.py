import os
import json
import time

REGISTRY_FILE = "apps.json"

TARGET_PROGRAMS = {

    "calculator" : "calc.exe",
    "notepad" : "notepad.exe",
    "text editor" : 'notepad.exe',
    "command prompt" : "cmd.exe",
    "google chrome" : "chrome.exe",
    "browser" : "chrome.exe",
    "chrome" : "chrome.exe",
    "file explorer" : "explorer.exe",
    "snipping tool" : "snippingtool.exe",
    "spotify" : "spotify.exe"
}

def build_app_registry():
    print("First boot detected scanning system for applications")
    start_time = time.perf_counter()
    user_profile = os.environ.get("USERPROFILE")
    search_directories = [
        os.environ.get("PROGRAMFILES"),
        os.environ.get("PROGRAMFILES(X86)"),
        os.path.join(user_profile,"AppData", "Local"),
        os.path.join(user_profile,"AppData", "Roaming")
    ]
    search_directories = [d for d in search_directories if d]
    found_apps = {}
    apps_to_find = list(set(TARGET_PROGRAMS.values()))
    for directory in search_directories:
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.lower() in apps_to_find:
                    absolute_path = os.path.join(root, file)
                    for alias, exe_name in TARGET_PROGRAMS.items():
                        if file.lower() == exe_name:
                            found_apps[alias] = absolute_path
                            print(f"found {alias} at: {absolute_path}")
                    apps_to_find.remove(file.lower())
            if not apps_to_find:
                break
        if not apps_to_find:
            break
    with open(REGISTRY_FILE, "w") as f:
        json.dump(found_apps, f, indent=4)
    print(f"Registry built in {round(time.perf_counter() - start_time, 1)} seconds")
    return found_apps
def load_apps_registry():
    if not os.path.exists(REGISTRY_FILE):
        return build_app_registry()
    else:
        with open(REGISTRY_FILE, "r") as f:
            return json.load(f)
