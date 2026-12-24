from PIL import Image
from google import genai
from google.genai import types
import json
from config import get_api_key
import time
client = genai.Client(api_key= get_api_key("gemini_key"))
prompt = """
You are Jarvis, a highly efficient AI assistant.
Analyze the user's input and choose the single best action from the schema below.
You must ONLY reply in a valid JSON object. Do not wrap your response in markdown text blocks or include any extra prose.

### ACTION SCHEMA ###

1. "get_weather"
   - Trigger: User asks about weather, temperature, rain, or forecasts.
   - Target Rule: Extract ONLY the city name (e.g., "London", "New York"). If no city is mentioned, default to an empty string "".

2. "play_youtube"
   - Trigger: User explicitly asks to PLAY a video or song on YouTube.
   - Target Rule: Extract the clean name of the video or song (e.g., "Bohemian Rhapsody", "Python tutorial"). Remove words like "play" or "on youtube".

3. "search_youtube"
   - Trigger: User asks to SEARCH or FIND something on YouTube, but doesn't say to play it yet.
   - Target Rule: Extract the exact search query.

4. "open_app"
   - Trigger: User requests to launch a local application.
   - Target Rule: Extract the exact name of the app in lowercase (e.g., "calculator", "notepad", "command prompt").

5. "get_time"
   - Trigger: User asks for the current time.
   - Target Rule: Set to an empty string "".

6. "get_date"
   - Trigger: User asks for the date, day, month, or year.
   - Target Rule: Set to an empty string "".

7. "analyze_screen"
   - Trigger: User asks you to look at the screen, read what's on display, see what they are doing, or help debug something visual.
   - Target Rule: Extract the specific question or request the user has about their screen (e.g., "Read the error message", "Summarize this page"). If they just say "look at my screen", set to "Describe what is on my screen".

8. "set_volume"
   - Trigger: User asks to adjust the system volume or mute the audio.
   - Target Rule: Extract ONLY the integer number from 0 to 100. If they say "mute", output "0". (e.g., "50").

9. "set_brightness"
   - Trigger: User asks to change the screen brightness.
   - Target Rule: Extract ONLY the integer number from 0 to 100. (e.g., "80").

10. "lock_pc"
    - Trigger: User asks to lock the system, lock the PC, or secure the workstation.
    - Target Rule: Set to an empty string "".

11. "general_chat"
    - Trigger: Used for standard greetings, general questions, talking, or anything that doesn't fit the actions above.
    - Target Rule: Write your actual, helpful assistant response directly here as a string.

12. "set_alarm"
    - Trigger: User asks to set an alarm, wake them up, or set a timer for a specific time.
    - Target Rule: Extract the exact time requested and convert it to 24-hour "HH:MM" format. 
      (e.g., "Set alarm for 7:30 AM" -> "07:30". "Wake me up at 2 PM" -> "14:00").

### JSON OUTPUT FORMAT ###
{
    "action": "chosen_action",
    "target": "extracted_target_based_on_rules"
}
"""
ROUTER_MODEL = "gemini-3.5-flash-lite"
VISION_MODEL = "gemini-helium"
brain_config = types.GenerateContentConfig(system_instruction=prompt, response_mime_type="application/json")
chat_session = client.chats.create(model=ROUTER_MODEL, config=brain_config)
last_interaction_time = time.time()
def brain(Pcommand):
    global last_interaction_time, chat_session
    current_time = time.time()
    if (current_time - last_interaction_time) >= 900:
        print("it has been 15 minutes since the last command. Wiping context...")
        chat_session = client.chats.create(model=ROUTER_MODEL, config=brain_config)
    last_interaction_time = current_time
    try:
        response = chat_session.send_message(Pcommand)
        return response.text

    except Exception as e:
        print(f"Error: {e}")
        return '{"action": "general_chat", "target": "I am sorry i am having some issues right now"}'

def image_recognition(query, image_path):
    try:
        with Image.open(image_path) as img:
            vision_prompt = f"""
                    You are Jarvis, an AI assistant looking through a computer screen.
                    The user has asked you: "{query}"
    
                    CRITICAL RULES FOR YOUR RESPONSE:
                    1. Speak naturally and conversationally.
                    2. Keep it concise. Summarize the main focal point of the screen. Ignore background clutter, taskbars, or tiny text unless specifically asked.
                    3. ABSOLUTELY NO MARKDOWN. Do not use asterisks (*), hashtags (#), or dashes (-). 
                    4. Spell out numbers or symbols exactly as they should be spoken out loud.
                    """
            vision_config = types.GenerateContentConfig(thinking_config=types.ThinkingConfig(thinking_level="low"))
            response = client.models.generate_content(model=VISION_MODEL, contents=[vision_prompt, img], config=vision_config)
            return response.text
    except Exception as e:
        print(f"Vision Error: {e}")
        return "i encountered an error with my optics"

def get_decision(Pcommand):
    response = brain(Pcommand)
    try:
        decision = json.loads(response)
        return [
            decision.get("action", "general_chat"),
            decision.get("target", "I am sorry I made a mistake")
        ]
    except json.JSONDecodeError:
        return ["general_chat", "I am sorry but i am having connection issues"]

def testing_brain(Pcommand):
    return {"action": "set_alarm", "target": "00:14"}