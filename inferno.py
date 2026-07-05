from tkinter import *
from PIL import Image, ImageTk, ImageSequence
import threading
import pyttsx3
import speech_recognition 
import datetime
import wikipedia
import webbrowser
import smtplib
import instaloader
import subprocess
import requests
import pyautogui
from pynput.keyboard import Key, Controller
import cohere # type: ignore

cohere_client = cohere.Client("vfne52cLmsYu3nK3V5WM6IMcBPV4SRB85nvTXdJI")  
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
keyboard = Controller()

def get_weather(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temperature = data['main']['temp']
        print(f"The temperature in {city} is {temperature}°C.") 
        if temperature is not None:
            text_area.insert(END, f"\nThe temperature in {city} is {temperature}°C.")
            speak(f"The temperature in {city} is {temperature}°C.")
        else:
            text_area.insert(END, "\nFailed to retrieve temperature data.")
            speak("Failed to retrieve temperature data.")
           
is_speaking = False

def speak(audio):
    global is_speaking
    is_speaking = True
    engine.say(audio)
    engine.runAndWait()
    is_speaking = False

def stop_speaking():
    global is_speaking
    if is_speaking:
        engine.stop()
        is_speaking = False
        text_area.insert(END, "\nSpeech stopped.\n")


def take_command():
    r = speech_recognition.Recognizer()
    try:
        with speech_recognition.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            r.energy_threshold = 300
            audio = r.listen(source, timeout=4, phrase_time_limit=5)
            try:
                print("Understanding...")
                query = r.recognize_google(audio, language='en-in')
                print(f"You Said (Voice): {query}")
                text_area.insert(END, f"\nYou Said (Voice): {query}\n")
                text_area.see(END)
                return query
            except Exception:
                text_area.insert(END, "\nCouldn't understand audio. Please type:\n")
                text_area.see(END)
                print("Couldn't understand. Switching to text input.")
                return get_text_input()
    except:
        text_area.see(END)
        return get_text_input()

def get_text_input():
    query = input("Type your command: ")
    text_area.insert(END, f"\nUser: {query}\n")
    text_area.see(END)
    return query


def initialize_inferno():
    while True:
        query = input("Type your command: ").lower()

        if 'wake up' in query:
            wish_me()
            process_commands()
            break

def wish_me():
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        text_area.insert(END,f"Good Morning!")
        speak("Good Morning!")
    elif 12 <= hour < 18:
        text_area.insert(END,f"Good Afternoon!")
        speak("Good Afternoon!")
    else:
        text_area.insert(END,f"Good Evening!")
        speak("Good Evening!")
    text_area.insert(END,f"I am Inferno Sir. Please tell me how may I help you\n")
    speak("I am Inferno Sir. Please tell me how may I help you")

def process_commands():
    remember = "" 
    while True:
        query = take_command().lower()
        if 'sleep' in query:
            speak("Going to sleep")
            initialize_inferno()
            break

        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            text_area.insert(END,f"{results}")
            speak(results)

        elif 'open youtube' in query:
            if 'command' in query:
                webbrowser.open("https://www.youtube.com/search?q=" + query[20:])
            else:
                webbrowser.open("https://www.youtube.com")

        elif 'pause' in query or 'play' in query:
            pyautogui.press("k")

        elif 'volume up' in query:
            keyboard.press(Key.media_volume_up)

        elif 'volume down' in query:
            keyboard.press(Key.media_volume_down)

        elif 'open google' in query:
            if 'command' in query:
                webbrowser.open("https://www.google.com/search?q=" + query[19:])
            else:
                webbrowser.open("https://www.google.com")

        elif 'weather' in query or "temperature" in query:
            b = query.split()
            get_weather(b[-1], '12e69e03d54260cfb21527cd22de99b8')

        elif 'the time' in query:
            str_time = datetime.datetime.now().strftime("%H:%M:%S")
            text_area.insert(END,f"\nSir, the time is {str_time}")
            speak(f"Sir, the time is {str_time}")

        elif 'who are you' in query or 'what\'s your name' in query:
            text_area.insert(END, f"\nHi sir I am Inferno, an assistant created by Vallabh Tatuskar to be used by humans for their ease")
            speak("Hi sir I am Inferno, an assistant created by Vallabh Tatuskar to be used by humans for their ease")

        elif 'open' in query:
            try:
                subprocess.Popen(query[5:])
                text_area.insert(END,f"\nOpened {query[5:]} successfully.")
                speak(f"Opened {query[5:]} successfully.")
            except FileNotFoundError:
                text_area.insert(END,f"\nError: {query[5:]} not found.")
                speak(f"Error: {query[5:]} not found.")
            except Exception as e:
                text_area.insert(END,f"\nAn error occurred: {e}")
                speak(f"An error occurred: {e}")

        elif 'instagram' in query:
            L = instaloader.Instaloader()
            L.login('vallabh_.25', '#1Vallabh1#')
            profile = instaloader.Profile.from_username(L.context, 'vallabh_.25')
            text_area.insert(END, f"Username: " + profile.username)
            text_area.insert(END, f"\nFull Name: " + profile.full_name)
            text_area.insert(END, f"\nBiography: " + profile.biography)
            text_area.insert(END, f"\nFollowers: " + str(profile.followers))
            text_area.insert(END, f"\nFollowing: " + str(profile.followees))

            speak("Username: " + profile.username)
            speak("Full Name: " + profile.full_name)
            speak("Biography: " + profile.biography)
            speak("Followers: " + str(profile.followers))
            speak("Following: " + str(profile.followees))

        elif "remember that" in query:
            remember = query[13:]

        elif "what do you remember" in query:
            if remember:
                text_area.insert(END,f"\nI remember that you said" + remember)
                speak("I remember that you said" + remember)
            else:
                text_area.insert(END,f"\nthere is nothing that you told me to remember")
                speak("there is nothing that you told me to remember")

        elif 'screenshot' in query:
            ss = pyautogui.screenshot()
            ss.save("ss.png")

        else:
            try:
                response = cohere_client.generate(
                    model='command-r-plus',
                    prompt=query,
                    max_tokens=300,
                    temperature=0.7
                )
                response_text = response.generations[0].text.strip()
                text_area.insert(END, f"\nInferno: {response_text}")
                speak(response_text)
            except Exception as e:
                error_message = f"Error processing AI response: {str(e)}"
                text_area.insert(END, f"\n{error_message}")
                speak("Sorry, I encountered an issue while generating a response.")

inferno_thread = threading.Thread(target=initialize_inferno)
inferno_thread.daemon = True  
inferno_thread.start()

root = Tk()
root.geometry("900x550")
root.resizable(False, False)
root.attributes("-topmost", True)


def play_gif():
    global img_sequence, current_frame
    img = Image.open("jarvis.gif")
    img_sequence = [frame.copy().resize((900, 500)) for frame in ImageSequence.Iterator(img)]
    current_frame = 0
    show_frame()

def show_frame():
    global current_frame
    resized_img = img_sequence[current_frame]
    resized_img = ImageTk.PhotoImage(resized_img)
    label.config(image=resized_img)
    label.image = resized_img
    current_frame += 1
    if current_frame < len(img_sequence):
        root.after(50, show_frame) 
    else:
        current_frame = 0
        root.after(0, play_gif)  

label = Label(root)
label.pack()

play_gif()
stop_button = Button(root, text="⏹", command=stop_speaking,
                     bg="black", fg="cyan", font=("Segoe UI", 10, "bold"),
                     relief=RAISED, bd=2)

stop_button.place(x=855, y=295)  # Adjust x, y as needed to fit your layout

text_area = Text(root, width=90, height=10, wrap=WORD, bg="black", bd=0, fg="cyan", font=("Times New Roman", 10))
text_area.place(x=0, y=335)  

scrollbar = Scrollbar(root, command=text_area.yview, bg="black", troughcolor="cyan", highlightbackground="cyan", width=15)
scrollbar.place(x=885, y=335, height=100)  
text_area.config(yscrollcommand=scrollbar.set)
root.mainloop()