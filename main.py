import speech_recognition as sr
import webbrowser
import pyttsx3
from groq import Groq


recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


def processcommand(c):
    client = Groq(api_key="Enter KEY")
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":c}]
)

    result =response.choices[0].message.content
    return result
   
    
    

if __name__ == "__main__":
    while True: 
        r = sr.Recognizer()
            # recognize speech using Sphinx
        try:
            with sr.Microphone() as source:
                print("Ative...")
                audio = r.listen(source)
                word= r.recognize_google(audio)
            if(word.lower() == "friday"):
                speak("yes boss")
                while True:

                    with sr.Microphone() as source:
                        r.adjust_for_ambient_noise(source)
                        audio = r.listen(source, timeout=4, phrase_time_limit=2)
                        command= r.recognize_google(audio)
                        print("You said:", command)
                        answer =processcommand(command)
                        print(answer)
                        speak(answer)
                    

                   
                    

        except sr.UnknownValueError:
            print("Could not understand audio")

        except sr.RequestError:
            print("Check your internet connection") 

