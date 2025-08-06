import tkinter as tk
from tkinter import filedialog
from tkinter.ttk import Combobox
import pyttsx3
import os

# Initialize the main window
root = tk.Tk()
root.title("Text to Speech")
root.geometry("1000x600")
root.configure(bg="#450011")

# Initialize pyttsx3 engine
engine = pyttsx3.init()

# Get available voices
voices = engine.getProperty('voices')

# Function to set voice and rate
def configure_engine(gender, speed):
    # Set voice (Male/Female)
    if gender == 'Male':
        engine.setProperty('voice', voices[0].id)
    elif gender == 'Female':
        engine.setProperty('voice', voices[1].id)

    # Set speed
    if speed == 'Slow':
        engine.setProperty('rate', 125)
    elif speed == 'Fast':
        engine.setProperty('rate', 200)
    else:
        engine.setProperty('rate', 150)

# Function to convert text to speech and play it
def convert():
    text = text_place.get(1.0, tk.END).strip()
    if not text:
        return

    gender = gender_combobox.get()
    speed = speed_combobox.get()

    configure_engine(gender, speed)
    engine.say(text)
    engine.runAndWait()

# Function to save speech as audio file
def download():
    text = text_place.get(1.0, tk.END).strip()
    if not text:
        return

    gender = gender_combobox.get()
    speed = speed_combobox.get()

    configure_engine(gender, speed)

    path = filedialog.askdirectory()
    if path:
        file_path = os.path.join(path, "text_audio.mp3")
        engine.save_to_file(text, file_path)
        engine.runAndWait()

# Text area
font_tuple = ("Comic Sans MS", 20, "bold")
text_place = tk.Text(root, font=font_tuple, bg="#e5dcde", relief=tk.GROOVE, wrap=tk.WORD)
text_place.place(x=50, y=50, width=900, height=300)

# Voice selection
font_tuple2 = ("Comic Sans MS", 14, "bold")
font_tuple3 = ("Comic Sans MS", 20, "bold")
tk.Label(root, text="Voice", font=font_tuple3, bg="#450011", fg="white").place(x=50, y=400)
gender_combobox = Combobox(root, values=['Male', 'Female'], font=font_tuple2, state='readonly', width=10)
gender_combobox.place(x=50, y=450, width=200)
gender_combobox.set('Male')

# Speed selection
tk.Label(root, text="Speed", font=font_tuple3, bg="#450011", fg="white").place(x=300, y=400)
speed_combobox = Combobox(root, values=['Fast', 'Normal', 'Slow'], font=font_tuple2, state='readonly', width=10)
speed_combobox.place(x=300, y=450, width=200)
speed_combobox.set('Normal')

# Buttons
convert_btn = tk.Button(root, text="Speak", font=font_tuple2, command=convert)
convert_btn.place(x=550, y=450, width=150)

download_btn = tk.Button(root, text="Download", font=font_tuple2, command=download)
download_btn.place(x=750, y=450, width=150)

# Run the application
root.mainloop()