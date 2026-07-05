# Inferno - AI Voice Assistant

Inferno is a desktop AI voice assistant built with Python and Tkinter. It combines voice recognition, text-to-speech, AI-powered conversations, and various automation features into a simple graphical interface.

## Features

*  Voice command recognition
*  AI-powered conversations using Cohere
*  Text-to-speech responses
*  Wikipedia search
*  Google search
*  Open and search YouTube
*  Weather information
*  Current time announcement
*  Screenshot capture
*  Media controls (Play/Pause, Volume Up, Volume Down)
*  Instagram profile information
*  Temporary memory ("remember that...")
*  Launch installed desktop applications
*  Animated GUI built with Tkinter

---

## Tech Stack

* Python 3
* Tkinter
* Pillow (PIL)
* SpeechRecognition
* pyttsx3
* Cohere API
* OpenWeatherMap API
* Wikipedia API
* Requests
* PyAutoGUI
* Instaloader
* Pynput

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/inferno.git
cd inferno
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

If you don't have a `requirements.txt`, install the packages manually:

```bash
pip install pillow pyttsx3 SpeechRecognition wikipedia requests pyautogui pynput instaloader cohere pyaudio
```

> **Note:** Installing `PyAudio` on Windows may require a compatible wheel depending on your Python version.

---

## Required Files

Place the following file in the project directory:

```
jarvis.gif
```

The application uses this GIF as its animated interface.

---

## Configuration

Before running the project:

* Replace the Cohere API key with your own.
* Replace the OpenWeatherMap API key with your own.
* If using the Instagram feature, provide your own Instagram credentials.

For security reasons, never commit API keys or passwords to GitHub. Store them using environment variables or a configuration file that is excluded from version control.

---

## Running the Project

```bash
python inferno.py
```

Say **"wake up"** to activate the assistant.

---

## Example Commands

* "Wake up"
* "Open YouTube"
* "Open Google"
* "Wikipedia Albert Einstein"
* "What's the weather in Mumbai?"
* "What time is it?"
* "Pause"
* "Volume up"
* "Take a screenshot"
* "Remember that my exam is tomorrow"
* "What do you remember?"
* "Sleep"

---

## Project Structure

```
Inferno/
│
├── inferno.py
├── jarvis.gif
├── README.md
└── requirements.txt
```

---

## Known Limitations

* Currently designed for Windows (uses Microsoft's SAPI5 for text-to-speech).
* Some features require an active internet connection.
* GUI updates are currently handled from a background thread, which may cause instability in some situations.
* Temporary memory is not persistent and resets when the application restarts.

---

## Future Improvements

* Better thread-safe GUI updates
* Offline speech recognition
* Persistent memory
* Wake-word detection without console input
* Email support
* Music player integration
* Calendar and reminder system
* Improved UI/UX
* Cross-platform compatibility

---

## Disclaimer

This project is intended for educational and personal use. Please do not hardcode API keys, passwords, or other sensitive credentials when sharing the project publicly.

---

## Author

**Vallabh Tatuskar**

If you found this project useful, feel free to ⭐ the repository.
