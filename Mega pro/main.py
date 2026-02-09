"""
1.pip install pyaudio speechrecongnition # both are two different tools separated by space
2.pip install setuptools
3.pip install pyttsx3 -----It converts text → spoken voice.



recognizer=sr.Recognizer() -- cant use first bcz pyttsx3 is imported first
engine = pyttsx3.init()#--initialise the pyttsx3
"""
import webbrowser
import pyttsx3
import speech_recognition as sr
import time
import musiclib #importing dictionary for other file named music lib

recognizer = sr.Recognizer()

def speak(text):
    print("Jarvis:", text)
    engine = pyttsx3.init('sapi5')   # recreate every time
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def process(c):
    #open applications
    if "open google" in c.lower():
        speak("opening google")
        webbrowser.open("https://www.google.com/")
    elif "open facebook" in c.lower():
        speak("opening facebook")
        webbrowser.open("https://www.facebook.com/")
    elif "open whatsapp" in c.lower():
        speak("opening whatsapp")
        webbrowser.open("whatsapp:")
    elif "open spotify" in c.lower():
        speak("opening spotify")
        webbrowser.open("spotify:")
    
    elif "open chat gpt" in c.lower():
        speak("opening chat gpt")
        webbrowser.open("https://www.chatgpt.com/")
    elif "open youtube" in c.lower():
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com/")

        #plays songs
    elif "play" in c.lower():
        song=c.lower().split(" ")[1]
        speak("playing "+song)
        link=musiclib.music[song] #music is the dictionary from where this links and  keys are stored 
        webbrowser.open(link)


    # open camera 
    elif "open camera" in c.lower():
        speak("opening camera")
        webbrowser.open("microsoft.windows.camera:")

if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=2)

            print("Recognizing...")
            word = recognizer.recognize_google(audio)
            print("Heard:", word)

            if "jarvis" in word.lower():
                speak("Yeah")
                # time.sleep(0.5)

                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = recognizer.listen(source,timeout=2)

                command = recognizer.recognize_google(audio)
                process(command)

        except Exception as e:
            print("Error:", e)