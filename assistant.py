import pyttsx3
import speech_recognition as sr
import datetime
import webbrowser
import pyautogui
import psutil

# Initialize voice engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Take voice input
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        speak("Sorry, I didn't catch that.")
        return ""

# Main assistant
def run_assistant():
    speak("Hello! How can I help you?")

    while True:
        command = take_command()

        # Exit
        if "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        # Time
        elif "time" in command:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time}")

        # Date
        elif "date" in command:
            date = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {date}")

        # Open Google
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")

        # Open YouTube
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

        # Screenshot
        elif "screenshot" in command:
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            speak("Screenshot taken")

        # Battery Status
        elif "battery" in command:
            battery = psutil.sensors_battery()
            percent = battery.percent
            speak(f"Battery is at {percent} percent")

        else:
            speak("Command not recognized")

# Run
run_assistant()