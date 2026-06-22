import speech_recognition as sr
import sys
import time
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import webbrowser
import subprocess


recognizer = sr.Recognizer()
print("Listening : )")
def open_website(text):
    
    text = text.lower().replace(" ","")
    if text == "openyoutube":
        webbrowser.open("https://www.youtube.com")
    if text == "opengoogle":
        webbrowser.open("https://www.google.com")
    if text == "opentaskmanager":
        subprocess.run(["taskmgr"])
    if text== "lockscreen":
        subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"])
    if text == "openspotify":
        webbrowser.open("https://www.spotify.com")
    if text == "openfile":
        subprocess.run(["explorer"])
    if text == "opencalculator":
        subprocess.run("calc")




with sr.Microphone() as mic:
   

    while True:
        try:
            print("Listening...")
            audio = recognizer.listen(mic)

            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            open_website(text)
            if text.lower() == "exit":
                print("Exiting...")
                break
        except Exception as e:
            print("Couldnt Understand or didnt process " + str(e))

