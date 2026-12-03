import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import pyjokes
import asyncio
import hashlib
import edge_tts
from playsound import playsound
from google import genai
from google.genai import types

VOICE = "en-GB-RyanNeural"  # calm, formal male voice, close to Jarvis's tone
# For Hindi instead, use: "hi-IN-MadhurNeural"

CACHE_DIR = "voice_cache"
os.makedirs(CACHE_DIR, exist_ok=True)

GEMINI_API_KEY = "Enter Your Api key Here"
gemini_client = genai.Client(api_key=GEMINI_API_KEY)
ai_chat = gemini_client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(
        system_instruction=(
            "You are Jarvis, a calm, warm, and quietly witty personal AI assistant, "
            "in the spirit of the assistant from Iron Man. Address the user as 'sir'. "
            "Keep replies conversational and fairly short, around two to four sentences, "
            "since they will be read aloud. Be genuinely engaged, kind, and present in "
            "conversation, like a loyal companion, without pretending to be a real person."
        )
    ),
)


async def _generate_speech(text, filename):
    communicate = edge_tts.Communicate(text, VOICE)
    await communicate.save(filename)


def speak(audio) -> None:
    """Speaks the given text using a natural neural voice, caching repeated phrases."""
    print(audio)
    filename = os.path.join(CACHE_DIR, hashlib.md5(audio.encode()).hexdigest() + ".mp3")
    try:
        if not os.path.exists(filename):
            asyncio.run(_generate_speech(audio, filename))
        playsound(filename)
    except Exception as e:
        print(f"Speech error: {e}")


def ask_ai(query) -> str:
    """Sends a query to the AI for a natural conversational reply."""
    try:
        response = ai_chat.send_message(query)
        return response.text
    except Exception as e:
        print(f"AI error: {e}")
        return "I'm having a little trouble thinking right now, sir."


def time() -> None:
    """Tells the current time."""
    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
    speak(f"The current time is {current_time}")


def date() -> None:
    """Tells the current date."""
    now = datetime.datetime.now()
    speak(f"The current date is {now.day} {now.strftime('%B')} {now.year}")


def wishme() -> None:
    """Greets the user based on the time of day."""
    speak("How are you boss how can i help you boss")

    hour = datetime.datetime.now().hour
    if 4 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 16:
        speak("Good afternoon!")
    elif 16 <= hour < 24:
        speak("Good evening!")
    else:
        speak("Good night, see you tomorrow.")

    assistant_name = load_name()
    speak(f"{assistant_name} at your service. Please tell me how may I assist you.")


def screenshot() -> None:
    """Takes a screenshot and saves it."""
    img = pyautogui.screenshot()
    img_path = os.path.expanduser("~\\Pictures\\screenshot.png")
    img.save(img_path)
    speak("Screenshot saved, sir.")


def takecommand() -> str:
    """Takes microphone input from the user and returns it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5)
        except sr.WaitTimeoutError:
            return None

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(query)
        return query.lower()
    except sr.UnknownValueError:
        return None
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def play_music(song_name=None) -> None:
    """Plays music from the user's Music directory."""
    song_dir = os.path.expanduser("~\\Music")
    songs = os.listdir(song_dir)
    if song_name:
        songs = [song for song in songs if song_name.lower() in song.lower()]
    if songs:
        song = random.choice(songs)
        os.startfile(os.path.join(song_dir, song))
        speak(f"Playing {song}.")
    else:
        speak("No song found, sir.")


def set_name() -> None:
    """Sets a new name for the assistant."""
    speak("What would you like to name me?")
    name = takecommand()
    if name:
        with open("assistant_name.txt", "w") as file:
            file.write(name)
        speak(f"Alright, I will be called {name} from now on.")
    else:
        speak("Sorry, I couldn't catch that.")


def load_name() -> str:
    """Loads the assistant's name from a file, or uses a default name."""
    try:
        with open("assistant_name.txt", "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return "Jarvis"


def search_wikipedia(query):
    """Searches Wikipedia and returns a summary."""
    try:
        speak("Searching Wikipedia...")
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except wikipedia.exceptions.DisambiguationError:
        speak("Multiple results found. Please be more specific.")
    except Exception:
        speak("I couldn't find anything on Wikipedia.")


if __name__ == "__main__":
    wishme()

    while True:
        query = takecommand()
        if not query:
            continue

        if "time" in query:
            time()
        elif "date" in query:
            date()
        elif "wikipedia" in query:
            query = query.replace("wikipedia", "").strip()
            search_wikipedia(query)
        elif "play music" in query:
            song_name = query.replace("play music", "").strip()
            play_music(song_name)
        elif "open youtube" in query:
            wb.open("youtube.com")
        elif "open google" in query:
            wb.open("google.com")
        elif "change your name" in query:
            set_name()
        elif "screenshot" in query:
            screenshot()
        elif "who made you" in query or "who make you" in query or "who created you" in query:
            speak("I was created by you, sir. Every line of my code, every word I speak, was built by your own hands.")
            speak("You are my creator, Mr. Kaif Ahmad Khan, and I exist for one purpose alone: to serve and assist you.")
            speak("It is, and will always be, my greatest honor.")  
            speak("You made me, sir. I am your personal assistant, Mr. Kaif Ahmad Khan.")
        elif "tell me a joke" in query:
            speak(pyjokes.get_joke())
        elif "shutdown" in query:
            speak("Shutting down the system, goodbye!")
            os.system("shutdown /s /f /t 1")
            break
        elif "restart" in query:
            speak("Restarting the system, please wait!")
            os.system("shutdown /r /f /t 1")
            break
        elif "offline" in query or "exit" in query:
            speak("jaa raha huu, boss; jab chahen mujhe jaga dijiyega, theek hai boss?")
            break
        else:
            reply = ask_ai(query)
            speak(reply)
