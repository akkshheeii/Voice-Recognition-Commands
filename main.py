import speech_recognition as sr
import sys
import pyaudiowpatch as pyaudio
sys.modules["pyaudio"] = pyaudio
import webbrowser

recognizer = sr.Recognizer()
print("Listening : )")
def open_website(text):
    text = text.lower().replace(" ", "")
    if text == "openyoutube":
        webbrowser.open("https://www.youtube.com")
    if text == "opengoogle":
        webbrowser.open("https://www.google.com")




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
