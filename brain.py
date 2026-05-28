from google import genai
from google.genai import types
import json



client = genai.Client(api_key="AIzaSyC9KfcGwmsKqsXyxiZvFC-0VfUWFH4wRHQ")
prompt = f"""
You are Jarvis, a highly efficient AI assistant.
Read the user's input and decide what action they want to take.
You must ONLY reply in valid JSON format. Do not add markdown formatting or extra text.

Choose ONE of these actions:
1. "get_weather" (if they ask about weather, rain, temperature)
2. "play_youtube" (if they explicitly ask to play a video/song on youtube)
3. "search_youtube" (if they ask to search youtube for something)
4. "open_app" (if they ask to open a local app such as calculator,Notepad)
5. "general_chat" (if they are just talking to you, asking a question, or greeting you)
6. "get_time" (if they ask for the current time)
7. "get_date" (if they ask for today's date, day or year)

Format your reply exactly like this:
{{"action": "chosen_action", "target": "the_city_or_search_term_or_the_local_app_or_your_reply"}}
"""
brain_config = types.GenerateContentConfig(system_instruction=prompt, response_mime_type="application/json")
chat_session = client.chats.create(model="gemini-2.5-flash", config=brain_config)
def brain(Pcommand):
    try:
        response = chat_session.send_message(Pcommand)
        return json.loads(response.text)

    except Exception as e:
        print(f"Error: {e}")
        return {"action": "general_chat", "target": "I am sorry i am having some issues right now"}

def testing_brain(Pcommand):
    return {"action": "general_chat", "target": "ohhnnh yeahhhh baby"}