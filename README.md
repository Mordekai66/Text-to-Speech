# Text-to-Speech - Desktop Application

**Text-to-Speech** is a lightweight, user-friendly desktop application that converts written text into spoken words.  
It allows users to type any text, select voice (male or female), choose the reading speed, and either listen to the voice or download it as an MP3 audio file — all in a few clicks!

---

## Features

- 🔊 Convert text to speech instantly
- 🧑‍🤝‍🧑 Choose between male and female voices
- ⏩ Select speech speed: Fast, Normal, or Slow
- 💾 Download speech as an `.mp3` audio file

---

## Application Preview

<img width="1247" height="786" alt="image" src="https://github.com/user-attachments/assets/d63aa14f-2ae5-4c6f-ae5c-c4a56996a68d" />

---

## How to Use

1. Clone the repo and move to `dist` folder
2. Double-click `Text-to-Speech.exe` to launch the application.
3. Type your text into the input area.
4. Choose your preferred voice and speed.
5. Click:
   - **Speak** to listen to the text,
   - **Download** to save it as an `.mp3` audio file.

> ⚠️ **Note:**  
> On some Windows systems, a SmartScreen warning may appear. Click **"More info" → "Run anyway"** to continue.

---

## Built With

- **Python 3**
- `Tkinter` – for the graphical user interface
- `pyttsx3` – for speech synthesis
- `os` and `filedialog` – for file saving

---

## Packaging Info

The `.exe` was generated using:

```bash
pyinstaller --noconfirm --onedir --windowed --icon "icon.ico" --upx-dir "path/2/upx"  "Text_to_Speech.py"
```
You can repackage or customize using PyInstaller if needed

---

## Repository Structure
```
Text-to-Speech/
│
├── dist/
│ └── Text to Speech.exe # The compiled executable
├── Text_to_Speech.py # Original Python source code
├── icon.ico # Application icon
├── LICENSE # project license
└── README.md # Project documentation
```

---

## License
This project is open-source and available under the MIT License.
