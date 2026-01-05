import pyautogui
def screenshot():
    try:
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screenshot.png')
        image = pyautogui.screenshot()
        image.save(file_path)
        speak(f"Screenshot taken and saved as {file_path}")
        print(f"Screenshot saved at {file_path}")
    except Exception as e:
        speak(f"Failed to take screenshot: {e}")
        print(f"Failed to take screenshot: {e}")
import os
import cv2
import time

def show_image(image_path):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    abs_image_path = os.path.join(script_dir, image_path)
    print(f"Current working directory: {os.getcwd()}")
    print(f"Looking for image at: {abs_image_path}")
    if not os.path.exists(abs_image_path):
        msg = f"Image file {abs_image_path} not found."
        print(msg)
        speak(msg)
        return
    img = cv2.imread(abs_image_path)
    if img is None:
        msg = f"Failed to load image {abs_image_path}."
        print(msg)
        speak(msg)
        return
    try:
        cv2.namedWindow('JARVIS', cv2.WINDOW_NORMAL)
        cv2.imshow('JARVIS', img)
        cv2.setWindowProperty('JARVIS', cv2.WND_PROP_TOPMOST, 1)
        print("Image window should be visible now. If you don't see it, check your taskbar or minimize other windows.")
        speak("Showing image now. Please click on the image window and press any key to close it.")
        time.sleep(0.5)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"Error displaying image: {e}")
        speak(f"Error displaying image: {e}")

# ===================== Imports =====================
import os
import sys
import time
import cv2
import pyttsx3
import wikipedia
import speech_recognition as sr
import webbrowser
import smtplib
import pyautogui
import datetime
import getpass
from utils import speak
from news import speak_news, getNewsUrl
from OCR import OCR
from diction import translate
from helpers import weather
from youtube import youtube
from sys import platform

# ===================== Utility Functions =====================
def screenshot():
    try:
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'screenshot.png')
        image = pyautogui.screenshot()
        image.save(file_path)
        speak(f"Screenshot taken and saved as {file_path}")
        print(f"Screenshot saved at {file_path}")
    except Exception as e:
        speak(f"Failed to take screenshot: {e}")
        print(f"Failed to take screenshot: {e}")

def show_image(image_path):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    abs_image_path = os.path.join(script_dir, image_path)
    print(f"Current working directory: {os.getcwd()}")
    print(f"Looking for image at: {abs_image_path}")
    if not os.path.exists(abs_image_path):
        msg = f"Image file {abs_image_path} not found."
        print(msg)
        speak(msg)
        return
    img = cv2.imread(abs_image_path)
    if img is None:
        msg = f"Failed to load image {abs_image_path}."
        print(msg)
        speak(msg)
        return
    try:
        cv2.namedWindow('JARVIS', cv2.WINDOW_NORMAL)
        cv2.imshow('JARVIS', img)
        cv2.setWindowProperty('JARVIS', cv2.WND_PROP_TOPMOST, 1)
        print("Image window should be visible now. If you don't see it, check your taskbar or minimize other windows.")
        speak("Showing image now. Please click on the image window and press any key to close it.")
        time.sleep(0.5)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    except Exception as e:
        print(f"Error displaying image: {e}")
        speak(f"Error displaying image: {e}")

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query

# ===================== Voice Engine Setup =====================
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# ===================== Main Assistant Class =====================
class Jarvis:
    def __init__(self) -> None:
        if platform == "linux" or platform == "linux2":
            self.chrome_path = '/usr/bin/google-chrome'
        elif platform == "darwin":
            self.chrome_path = 'open -a /Applications/Google\ Chrome.app'
        elif platform == "win32":
            chrome_path1 = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
            chrome_path2 = 'C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe'
            if os.path.exists(chrome_path1):
                self.chrome_path = chrome_path1
            elif os.path.exists(chrome_path2):
                self.chrome_path = chrome_path2
            else:
                print('Chrome not found in standard locations. Please install Chrome or update the path.')
                exit(1)
        else:
            print('Unsupported OS')
            exit(1)
        webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(self.chrome_path))

    def wishMe(self) -> None:
        hour = int(datetime.datetime.now().hour)
        if hour >= 0 and hour < 12:
            speak("Good Morning SIR")
        elif hour >= 12 and hour < 18:
            speak("Good Afternoon SIR")
        else:
            speak('Good Evening SIR')
        weather(speak)
        speak('I am JARVIS. Please tell me how can I help you SIR?')

    def sendEmail(self, to, content) -> None:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login('email', 'password')
        server.sendmail('email', to, content)
        server.close()

    def execute_query(self, query):
        print(f"Recognized command: {query}")
        q = query.lower()
        handled = False
        if 'wikipedia' in q:
            speak('Searching Wikipedia....')
            q = q.replace('wikipedia', '').strip()
            try:
                if not q:
                    raise ValueError('No search term provided for Wikipedia.')
                results = wikipedia.summary(q, sentences=2)
                speak('According to Wikipedia')
                print(results)
                speak(results)
            except Exception as e:
                print(f"Wikipedia error: {e}")
                speak(f"Sorry, I could not find information on Wikipedia for your query.")
            handled = True
        elif 'youtube downloader' in q:
            exec(open('youtube_downloader.py').read())
            handled = True
        elif 'voice' in q:
            if 'female' in q:
                engine.setProperty('voice', voices[1].id)
            else:
                engine.setProperty('voice', voices[0].id)
            speak("Hello Sir, I have switched my voice. How is it?")
            handled = True
        elif ('show' in q and 'image' in q) or ('show' in q and 'jarvis' in q) or ('image' in q and 'jarvis' in q):
            show_image('jarvis.jpg')
            handled = True
        if 'jarvis are you there' in q:
            speak("Yes Sir, at your service")
            handled = True
        if 'jarvis who made you' in q:
            speak("Yes Sir, my master build me in AI")
            handled = True
        elif 'open youtube' in q:
            webbrowser.get('chrome').open_new_tab('https://youtube.com')
            handled = True
        elif 'open amazon' in q:
            webbrowser.get('chrome').open_new_tab('https://amazon.com')
            handled = True
        elif 'cpu' in q:
            cpu()
            handled = True
        elif 'joke' in q:
            joke()
            handled = True
        elif 'screenshot' in q:
            speak("taking screenshot")
            screenshot()
            handled = True
        elif 'open google' in q:
            webbrowser.get('chrome').open_new_tab('https://google.com')
            handled = True
        elif 'open stack overflow' in q:
            webbrowser.get('chrome').open_new_tab('https://stackoverflow.com')
            handled = True
        elif 'play music' in q:
            music_path = "Don Omar - Danza Kuduro (Audio) ft. Lucenzo.mp3"
            if os.path.exists(music_path):
                os.startfile(music_path)
            else:
                speak(f"Music file not found at {music_path}. Please update the path in the code or add your music file.")
            handled = True
        elif 'search youtube' in q:
            speak('What you want to search on Youtube?')
            youtube(takeCommand())
            handled = True
        elif 'the time' in q:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f'Sir, the time is {strTime}')
            handled = True
        elif 'search' in q:
            speak('What do you want to search for?')
            search = takeCommand()
            url = 'https://google.com/search?q=' + search
            webbrowser.get('chrome').open_new_tab(url)
            speak('Here is What I found for' + search) 
            handled = True
        elif 'search codepen' in q:
            speak('opening codepen')
            search = takeCommand()
            url = 'https://google.com/codepen'
            webbrowser.get('chrome').open_new_tab(url)
            speak('opening codepen' + search)
            handled = True
        
        elif 'location' in q:
            speak('What is the location?')
            location = takeCommand()
            url = 'https://google.nl/maps/place/' + location + '/&amp;'
            webbrowser.get('chrome').open_new_tab(url)
            speak('Here is the location ' + location)
            handled = True
        elif 'your master' in q:
            if platform == "win32" or "darwin":
                speak('ROHAN is my master. He created me couple of days ago')
            elif platform == "linux" or platform == "linux2":
                name = getpass.getuser()
                speak(name, 'is my master. ROHAN IS MY MASTER');
            handled = True
        elif 'your name' in q:
            speak('My name is JARVIS')
            handled = True
        elif 'who made you' in q:
            speak('I was created by my AI master in 2025')
            handled = True
        elif 'stands for' in q:
            speak('J.A.R.V.I.S stands for JUST A RATHER VERY INTELLIGENT SYSTEM')
            handled = True
        elif 'open code' in q:
            if platform == "win32":
                vscode_path = os.path.join(os.environ['LOCALAPPDATA'], 'Programs', 'Microsoft VS Code', 'Code.exe')
                if os.path.exists(vscode_path):
                    os.startfile(vscode_path)
                else:
                    speak("VS Code is not installed in the default location. Please install it or update the path in the code.")
            elif platform == "linux" or platform == "linux2" or "darwin":
                os.system('code .')
            handled = True
        elif 'shutdown' in q:
            if platform == "win32":
                os.system('shutdown /p /f')
            elif platform == "linux" or platform == "linux2" or "darwin":
                os.system('poweroff')
            handled = True
        elif 'your friend' in q:
            speak('My friends are Google assisstant alexa and siri')
            handled = True
        elif 'github' in q:
            webbrowser.get('chrome').open_new_tab('https://github.com/rohandharmijwar')
            handled = True
        elif 'remember that' in q:
            speak("what should i remember sir")
            rememberMessage = takeCommand()
            speak("you said me to remember"+rememberMessage)
            remember = open('data.txt', 'w')
            remember.write(rememberMessage)
            remember.close()
            handled = True
        elif 'do you remember anything' in q:
            remember = open('data.txt', 'r')
            speak("you said me to remember that" + remember.read())
            handled = True
        elif 'sleep' in q:
            sys.exit()
            handled = True
        elif 'dictionary' in q:
            speak('What you want to search in your intelligent dictionary?')
            translate(takeCommand())
            handled = True
        elif 'news' in q:
            speak('Ofcourse sir..')
            try:
                speak_news()
            except Exception as e:
                print(f"Error in speak_news: {e}")
                speak(f"Sorry, I could not fetch the news due to an error.")
            speak('Do you want to read the full news...')
            test = takeCommand()
            if 'yes' in test:
                speak('Ok Sir, Opening browser...')
                webbrowser.open(getNewsUrl())
                speak('You can now read the full news from this website.')
            else:
                speak('No Problem Sir')
            handled = True
        elif 'email to ROHAN' in q:
            try:
                speak('What should I say?')
                content = takeCommand()
                to = 'email'
                self.sendEmail(to, content)
                speak('Email has been sent!')
            except Exception as e:
                speak('Sorry sir, Not able to send email at the moment')
            handled = True
        if not handled:
            speak("Sorry, I didn't understand that. Please try again or say 'help' for options.")

def wakeUpJARVIS():
    bot_ = Jarvis()
    bot_.wishMe()
    while True:
        query = takeCommand().lower()
        bot_.execute_query(query)

if __name__ == '__main__':
    recognizer = cv2.face.LBPHFaceRecognizer_create() # Local Binary Patterns Histograms
    recognizer.read('trainer.yml')   #load trained model
    cascadePath = os.path.join(os.path.dirname(__file__), "haarcascade_frontalface_default.xml")
    faceCascade = cv2.CascadeClassifier(cascadePath) #initializing haar cascade for object detection approach
    if faceCascade.empty():
        print("Error loading cascade file. Check the path and file integrity.")
        print("Cascade path being used:", cascadePath)
        exit(1)
    font = cv2.FONT_HERSHEY_SIMPLEX #denotes the font type
    id = 2 #number of persons you want to Recognize
    names = ['','ROHAN']  #names, leave first empty bcz counter starts from 0
    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW) #cv2.CAP_DSHOW to remove warning
    cam.set(3, 640) # set video FrameWidht
    cam.set(4, 480) # set video FrameHeight
    minW = 0.1*cam.get(3)
    minH = 0.1*cam.get(4)
    while True:
        ret, img =cam.read() #read the frames using the above created object
        converted_image = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  #The function converts an input image from one color space to another
        faces = faceCascade.detectMultiScale( 
            converted_image,
            scaleFactor = 1.2,
            minNeighbors = 5,
            minSize = (int(minW), int(minH)),
        )
        for(x,y,w,h) in faces:
            cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2) #used to draw a rectangle on any image
            id, accuracy = recognizer.predict(converted_image[y:y+h,x:x+w]) #to predict on every single image
            if (accuracy < 100):
                speak("Optical Face Recognition Done. Welcome BOSS")
                cam.release()
                cv2.destroyAllWindows()
                wakeUpJARVIS()
            else:
                speak("Optical Face Recognition Failed")
                break;


    
