import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

# pip install pocketsphinx

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "ae4736ce6f4d47d5a7b39fdd24f098ea"

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

    # Initialize Pygame mixer
    pygame.mixer.init()

    # Load the MP3 file
    pygame.mixer.music.load('temp.mp3')

    # Play the MP3 file
    pygame.mixer.music.play()

    # Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def aiProcess(command):
    client = OpenAI(api_key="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",)

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
            {"role": "user", "content": command}
        ]
    )

    return completion.choices[0].message.content

def processCommand(c):
    if c.lower() == "open google":
        webbrowser.open("https://www.google.com")
    elif c.lower() == "open youtube":
        webbrowser.open("https://www.youtube.com")
    elif c.lower() == "open facebook":
        webbrowser.open("https://www.facebook.com")
    elif c.lower() == "open twitter":
        webbrowser.open("https://www.twitter.com")
    elif c.lower() == "open instagram":
        webbrowser.open("https://www.instagram.com")
    elif c.lower() == "open linkedin":
        webbrowser.open("https://www.linkedin.com")
    elif c.lower() == "open github":
        webbrowser.open("https://www.github.com")
    elif c.lower() == "open stack overflow":
        webbrowser.open("https://stackoverflow.com")
    elif c.lower() == "open reddit":
        webbrowser.open("https://www.reddit.com")
    elif c.lower() == "open quora":
        webbrowser.open("https://www.quora.com")
    elif c.lower() == "open whatsapp":
        webbrowser.open("https://web.whatsapp.com")
    elif c.lower() == "open telegram":
        webbrowser.open("https://web.telegram.org")
    elif c.lower() == "open gmail":
        webbrowser.open("https://mail.google.com")
    elif c.lower() == "open outlook":
        webbrowser.open("https://outlook.live.com")
    elif c.lower() == "open hotmail":
        webbrowser.open("https://outlook.live.com")
    elif c.lower() == "open yahoo":
        webbrowser.open("https://mail.yahoo.com")
    elif c.lower() == "open bing":
        webbrowser.open("https://www.bing.com")
    elif c.lower() == "open duckduckgo":
        webbrowser.open("https://www.duckduckgo.com")
    elif c.lower() == "open amazon":
        webbrowser.open("https://www.amazon.com")
    elif c.lower() == "open flipkart":
        webbrowser.open("https://www.flipkart.com")
    elif c.lower() == "open snapdeal":
        webbrowser.open("https://www.snapdeal.com")
    elif c.lower() == "open myntra":
        webbrowser.open("https://www.myntra.com")
    elif c.lower() == "open ajio":
        webbrowser.open("https://www.ajio.com")
    elif c.lower() == "open paytm":
        webbrowser.open("https://www.paytm.com")
    elif c.lower() == "open phonepe":
        webbrowser.open("https://www.phonepe.com")
    elif c.lower() == "open google pay":
        webbrowser.open("https://pay.google.com")
    elif c.lower() == "open bhim":
        webbrowser.open("https://www.bhimupi.org.in")
    elif c.lower() == "open upi":
        webbrowser.open("https://www.npci.org.in/what-is-upi")
    elif c.lower() == "open ola":
        webbrowser.open("https://www.olacabs.com")
    elif c.lower() == "open uber":
        webbrowser.open("https://www.uber.com")
    elif c.lower() == "open zomato":
        webbrowser.open("https://www.zomato.com")
    elif c.lower() == "open swiggy":
        webbrowser.open("https://www.swiggy.com")
    elif c.lower() == "open dominos":
        webbrowser.open("https://www.dominos.co.in")
    elif c.lower() == "open pizza hut":
        webbrowser.open("https://www.pizzahut.co.in")
    elif c.lower() == "open kfc":
        webbrowser.open("https://www.kfc.co.in")
    elif c.lower() == "open mcdonalds":
        webbrowser.open("https://www.mcdonalds.co.in")
    elif c.lower() == "open burger king":
        webbrowser.open("https://www.burgerking.co.in")
    elif c.lower() == "open subway":
        webbrowser.open("https://www.subway.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ", 1)[1]  # Get the song name after "play"
        link = musicLibrary.music.get(song)
        if link:
            webbrowser.open(link)
            speak(f"playing {song}")
        else:
            speak(f"Sorry, I couldn't find the song '{song}' in your library.")
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])
            for article in articles[:5]:
                speak(article['title'])
    else:
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
   if __name__ == "__main__":
    # Start by greeting the user
    speak("Jarvis is in your service, Mister Prateek Pandey")
    
    activated = False  # This flag will track if 'Jarvis' was spoken

    while True:
        recognizer = sr.Recognizer()

        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)

        try:
            command = recognizer.recognize_google(audio, language="en-in")
            print(f"You said: {command}")

            # First time activation with "jarvis"
            if not activated and "jarvis" in command.lower():
                speak("Yes sir")
                activated = True

            # After activation, handle all commands directly
            elif activated:
                # Say 'stop' or 'exit' to deactivate
                if "stop" in command.lower() or "exit" in command.lower():
                    speak("Shutting down. Goodbye sir!")
                    break

                # Process the user's command
                processCommand(command)

        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
