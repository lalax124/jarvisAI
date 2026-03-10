import webbrowser
from gtts import gTTs
import speech_recognition as sr
import time
import os
import sys
from PyQt5.QtWidgets import QApplication, QLabel, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QWidget

tts = gTTS(text=str(input("Enter your name: ")), lang="en", slow=False)

def speak(text):
    """Speaks the given text using the computer's voice."""
    tts = gTTS(text=text, lang="en", slow=False)
    tts.save("output.mp3")
    os.system("start output.mp3")

def takeCommand():
    """Takes audio input from the microphone and returns the recognized text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source, timeout=5, phrase_time_limit=5)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I did not hear you correctly.")
        speak("Sorry, I did not hear you correctly.")
        return ""
    except sr.RequestError as e:
        print(f"Could not request results from Google Speech Recognition service; {e}")
        speak("Sorry, there was an error with the speech recognition service.")
        return ""
    except sr.WaitTimeoutError:
        print("Listening timed out")
        speak("Sorry, I didn't hear anything.")
        return ""

def open_website(url):
    """Opens the given URL in the default web browser."""
    try:
        if "chat gpt" in url.lower():
            webbrowser.open("https://chat.openai.com/")
            speak("Opening your chat gpt")
        elif "youtube" in url.lower():
            webbrowser.open("https://www.youtube.com/")
            speak("Opening youtube")
        elif "google" in url.lower():
            webbrowser.open("https://www.google.com")
            speak("Opening Google")
        else:
            webbrowser.open(url)
            speak(f"Opening {url}")
    except webbrowser.Error:
        speak(f"Sorry, I couldn't open {url}.")
def close_website(url):
    """Closes the given URL in the default web browser."""
    try:
        if "chat gpt" in url.lower():
            os.system("taskkill /f /im chrome.exe")
            speak("Closing your chat gpt")
        elif "youtube" in url.lower():
            os.system("taskkill /f /im chrome.exe")
            speak("Closing youtube")
        elif "google" in url.lower():
            os.system("taskkill /f /im chrome.exe")
            speak("Closing Google")
        else:
            os.system("taskkill /f /im chrome.exe")
            speak(f"Closing {url}")
    except webbrowser.Error:
        speak(f"Sorry, I couldn't close {url}.")

def open_application(app_name):
    """Opens the specified application."""
    try:
        if "notepad" in app_name.lower():
            os.startfile("notepad.exe")
            speak("Opening Notepad")
        elif "clock" in app_name.lower():
            os.startfile("clock.py")
            speak("Opening Clock")
        elif "calendar" in app_name.lower():
            os.startfile("calendar.py")
            speak("Opening Calendar")
        elif "calculator" in app_name.lower():
            os.startfile("calc.exe")
            speak("Opening Calculator")
        elif "command prompt" in app_name.lower() or "open cmd" in app_name.lower():
            os.startfile("cmd.exe")
            speak("Opening Command Prompt")
        elif "visual studio code" in app_name.lower() or "vs code" in app_name.lower():
            os.startfile("C:/Program Files/Microsoft VS Code/Code.exe")
            speak("Opening Visual Studio Code")
        else:
            speak(f"Sorry, I don't know how to open {app_name}.")
    except FileNotFoundError:
        speak(f"Sorry, I couldn't find {app_name}.")
    except Exception as e:
        speak(f"Sorry, there was an error opening {app_name}. Error: {e}")

def close_application(app_name):
    """Closes the specified application."""
    try:
        if "close notepad" in app_name.lower():
            os.system("taskkill /f /im notepad.exe")
            speak("Closing Notepad")
        elif "close calculator" in app_name.lower():
            os.system("taskkill /f /im calc.exe")
            speak("Closing Calculator")
        elif "close command prompt" in app_name.lower() or "cmd" in app_name.lower():
            os.system("taskkill /f /im cmd.exe")
            speak("Closing Command Prompt")
        elif "close vs code" in app_name.lower() or "exit vs code" in app_name.lower():
            os.system("taskkill /f /im Code.exe")
            speak("Closing Visual Studio Code")
        elif "close clock" in app_name.lower():
            speak("Closing Clock")
        elif "close calendar" in app_name.lower():
            speak("Closing Calendar")
        else:
            speak(f"Sorry, I don't know how to close {app_name}.")
    except Exception as e:
        speak(f"Sorry, there was an error closing {app_name}. Error: {e}")

class NameWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700, 300, 500, 500)
        self.setWindowTitle("Name Input")

        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        self.label = QLabel("", self)

        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()
        central_widget.setLayout(layout)

        self.line_edit.setStyleSheet("font-size: 24px; font-family: Arial;")
        self.button.setStyleSheet("font-size: 20px; font-family: Arial;")
        self.label.setStyleSheet("font-size: 20px; font-family: Arial;")

        layout.addWidget(self.line_edit)
        layout.addWidget(self.button)
        layout.addWidget(self.label)

        self.button.clicked.connect(self.submit)

    def submit(self):
        entered_text = self.line_edit.text()
        self.label.setText(f"You entered: {entered_text}")
        print(entered_text)
        global user_name
        user_name = entered_text
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    name_window = NameWindow()
    name_window.show()
    app.exec_()

    if 'user_name' in globals():
        speak(f"Hello, {user_name}. I am Poku. How can I help you?")
    else:
        speak("Hello, I am Poku. How can I help you?")

    while True :
        query = takeCommand()
        if query:
            if "how are you" in query:
                if 'user_name' in globals():
                    speak(f"I am fine, {user_name}. How are you doing?")
                else:
                    speak("I am fine. How are you doing?")
            elif "open" in query:
                if "google" in query or "youtube" in query or "chat gpt" in query:
                    open_website(query)
            elif "open" in query:
                if "notepad" in query or "clock" in query or "calendar" in query or "calculator" in query or "command prompt" in query or "visual studio code" in query:
                    open_application(query)
            elif "close" in query:
                close_application(query)
            elif "bye" in query or "quit" in query or "stop" in query or "exit" in query or "now close" in query or "now quit" in query or "now stop" in query or "now exit" in query:
                speak("Goodbye!")
                break
            else:
                speak(f"You said: {query}")
        time.sleep(1)

