import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import musicLibrary
from client import aiProcess

recognizer = sr.Recognizer()
engine = pyttsx3.init()
import os
newsapi = os.getenv("NEWSAPI_KEY")

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
    r = requests.get(url, timeout=10)
    articles = r.json().get("articles", []) if r.status_code == 200 else []

    # Fallback if top-headlines returns empty on a free NewsAPI tier
    if not articles:
        fallback_url = (
            f"https://newsapi.org/v2/everything?q=india"
            f"&sortBy=publishedAt&language=en&apiKey={newsapi}"
        )
        r = requests.get(fallback_url, timeout=10)
        if r.status_code == 200:
            articles = r.json().get("articles", [])

    return articles[:5]


def processCommand(c):
    cmd = c.lower().strip()

    if "open google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open instagram" in cmd:
        speak("Opening Instagram")
        webbrowser.open("https://instagram.com")
    elif "open youtube" in cmd:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
    elif "open spotify" in cmd:
        speak("Opening Spotify")
        webbrowser.open("https://spotify.com")

    elif cmd.startswith("play "):
        song = cmd.replace("play ", "", 1).strip()
        link = musicLibrary.music.get(song)
        if link:
            speak(f"Playing {song}")
            webbrowser.open(link)
        else:
            speak(f"Sorry, I could not find {song} in your music library.")

    elif "news" in cmd:
        speak("Fetching top headlines")
        try:
            articles = get_news()
            if not articles:
                speak("Sorry, no news headlines are available right now.")
            for article in articles:
                title = article.get("title")
                if title:
                    speak(title)
        except Exception as e:
            print(f"News error: {e}")
            speak("Sorry, I could not fetch the news.")

    elif cmd in ("stop", "exit", "quit", "goodbye jarvis", "shut down"):
        speak("Shutting down. Goodbye!")
        return False

    else:
        try:
            output = aiProcess(c)
            speak(output)
        except Exception as e:
            print(f"AI error: {e}")
            speak("Sorry, I ran into an error connecting to Gemini.")

    return True


if __name__ == "__main__":
    speak("Initializing Jarvis")
    running = True

    while running:
        try:
            with sr.Microphone() as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.3)
                print("Listening for wake word 'Jarvis'...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio)
            print(f"Heard: {word}")

            if "jarvis" in word.lower():
                speak("Yes?")
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source, duration=0.2)
                    print("Jarvis Active - Listening for command...")
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)

                command = recognizer.recognize_google(audio)
                print(f"Command: {command}")
                running = processCommand(command)

        except sr.WaitTimeoutError:
            pass
        except sr.UnknownValueError:
            pass
        except Exception as e:
            print(f"Error: {e}")