import webbrowser
import requests
import pywhatkit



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

def play_youtube(video_name):
    pywhatkit.playonyt(video_name)

def search_youtube(search_term):
    webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")