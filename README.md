# TMinimal Desktop App Launcher

A custom PyQt6-powered desktop app launcher made by **Timmy675g**.  
Includes music, animated backgrounds, app launching, and daily motivational quotes — all wrapped in retro pixel font goodness.

---

## 🚀 Features

- 🎵 **Auto-playing background music** (with volume fade-in)
- 🌅 **Time-based animated background** (morning, afternoon, evening)
- 🖼️ Custom UI using **Press Start 2P** pixel font
- 🖱️ Dynamic app launcher grid from `apps.json`
- 💬 **Quote of the Day** (loaded from `quotes.json`)
- 🕒 Live digital clock display
- 🎧 Random track playback w/ now playing label
- 🪄 Auto-starts with Windows (added to registry)

---

## 🛠️ How to Run

1. Make sure Python 3.10+ is installed
2. Install requirements:
    ```bash
    pip install PyQt6
    ```
3. Run the app:
    ```bash
    python design.py
    ```

> Optional: Convert to `.exe` using `pyinstaller` for Windows startup

---

## 📁 Folder Structure

DekstopApp/
├── music/ # MP3 background tracks
├── icons/ # Icons for launcher buttons
├── backgrounds/ # Animated .gif backgrounds (morning/afternoon/evening)
├── Press_Start_2P/ # Retro pixel font
├── apps.json # App launcher configuration
├── quotes.json # Quotes of the Day
├── design.py # Main launcher script
└── README.md # You're reading this