import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime

engine = pyttsx3.init()

def talk(text):
    engine.say(text)
    engine.runAndWait()

listener = sr.Recognizer()

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()

            print(command)

            if "youtube" in command:
                talk("Opening YouTube")
                pywhatkit.playonyt("YouTube")

            elif "time" in command:
                time = datetime.datetime.now().strftime('%I:%M %p')
                print(time)
                talk("Current time is " + time)

            elif "stop" in command:
                talk("Goodbye")
                break

    except Exception as e:
        print(e)