import win32com.client

engine = win32com.client.Dispatch("SAPI.SpVoice")
voices = engine.GetVoices()

print("--- Installed Windows Voices ---")
for index, voice in enumerate(voices):
    print(f"Index {index}: {voice.GetDescription()}")

    # Have each voice introduce itself!
    engine.Voice = voices.Item(index)
    engine.Speak(f"Hello, I am voice number {index}")