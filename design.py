import sys, os, subprocess, webbrowser, random
import winreg
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QGridLayout, QGraphicsDropShadowEffect
)
from PyQt6.QtGui import QFont, QIcon, QColor, QMovie
from PyQt6.QtCore import Qt, QSize, QTimer, QUrl
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput
from PyQt6.QtGui import QFontDatabase, QFont
import json
import random

is_playing = True

app_name = "DesktopApp"
exe_path = r'C:\Users\klikg\Documents\CodingProject\DekstopApp\dist\design.exe'

key = winreg.OpenKey(
    winreg.HKEY_CURRENT_USER,
    r"Software\Microsoft\Windows\CurrentVersion\Run",
    0, winreg.KEY_SET_VALUE
)

winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exe_path)
winreg.CloseKey(key)

print("✅ App added to Windows startup!")

#Replace with this if you want to remove the app from startup :
#app_name = "DesktopApp"

#try:
    #key = winreg.OpenKey(
        #winreg.HKEY_CURRENT_USER,
        #r"Software\Microsoft\Windows\CurrentVersion\Run",
        #0, winreg.KEY_ALL_ACCESS
    #)
    #winreg.DeleteValue(key, app_name)
    #winreg.CloseKey(key)
    #print("✅ App removed from startup.")
#except FileNotFoundError:
    #print("⚠️ Not found in startup list.")

greetings_list = [
    "This again? Sure i guess",
    "Nice choice!",
    "Alright, firing it up!",
    "Let's make today.. Productive?",
    "Excellent pick!"
]

hour = datetime.now().hour
if hour < 12:
    background_gif = "backgrounds/morning.gif"
    shadow_color = QColor(255, 215, 0)
elif hour < 18:
    background_gif = "backgrounds/afternoon.gif"
    shadow_color = QColor(255, 140, 0)
else:
    background_gif = "backgrounds/evening.gif"
    shadow_color = QColor(135, 206, 235)

app = QApplication(sys.argv)
QFontDatabase.addApplicationFont("Press_Start_2P/PressStart2P-Regular.ttf")
app.setFont(QFont("Press Start 2P", 9))
window = QWidget()
window.setWindowTitle("TMinimal Desktop App by Timmy675g")
window.setWindowIcon(QIcon("icons/launcher_icon.png"))
window.setGeometry(100, 100, 1280, 720)

def load_random_quote():
    try:
        with open("quotes.json", "r", encoding="utf-8") as f:
            quotes = json.load(f)
            return random.choice(quotes)
    except Exception as e:
        return "“Quote unavailable.”"

quote = load_random_quote()

background_label = QLabel(window)
movie = QMovie(background_gif)
background_label.setMovie(movie)
movie.start()
background_label.setScaledContents(True)
background_label.setGeometry(0, 0, 1280, 720)

audio_output = QAudioOutput()
player = QMediaPlayer()
player.setAudioOutput(audio_output)

audio_output.setVolume(0)
target_volume = 50
current_volume = 40

music_dir = os.path.join(os.path.dirname(__file__), "music")
tracks = [f for f in os.listdir(music_dir) if f.endswith(".mp3")]

fade_timer = QTimer()
fade_timer.setInterval(100)

def fade_in_music():
    try:
        fade_timer.timeout.disconnect()
    except TypeError:
        pass  # No existing connection, all good

    def step():
        global current_volume
        if current_volume < target_volume:
            current_volume += 5
            audio_output.setVolume(current_volume)
        else:
            fade_timer.stop()

    fade_timer.timeout.connect(step)
    fade_timer.start()

def fade_out_music(callback=None):
    try:
        fade_timer.timeout.disconnect()
    except TypeError:
        pass  # No existing connection, safe to continue

    def step():
        global current_volume
        if current_volume > 0:
            current_volume -= 5
            audio_output.setVolume(current_volume)
        else:
            fade_timer.stop()
            if callback:
                callback()

    fade_timer.timeout.connect(step)
    fade_timer.start()

overlay_layout = QVBoxLayout()
overlay_layout.setSpacing(40)
overlay_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

quote = load_random_quote()
quote_label = QLabel(f"💬 {quote}")
quote_label.setWordWrap(True)
quote_label.setStyleSheet("color: white; font-style: italic; font-size: 14px;")
quote_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
overlay_layout.addWidget(quote_label)

start_msg = "Good Morning, Timmy!" if hour < 12 else "Good Afternoon, Timmy!" if hour < 18 else "Good Evening, Timmy!" #If you want to change the greeting text, just change the text inside the quotes
greeting = QLabel(start_msg)
greeting.setFont(QFont("Press Start 2P", 14))
greeting.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 28px;
    text-shadow: 2px 2px 6px black;
""")
greeting.setAlignment(Qt.AlignmentFlag.AlignCenter)
overlay_layout.addWidget(greeting)

clock_label = QLabel()
clock_label.setFont(QFont("Press Start 2P", 10))
clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
clock_label.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 22px;
""")
overlay_layout.addWidget(clock_label)

now_playing_label = QLabel("Now Playing: Nothing")
now_playing_label.setFont(QFont("Press Start 2P", 10))
now_playing_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
now_playing_label.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 20px;
""")
overlay_layout.addWidget(now_playing_label)

def update_clock():
    now = datetime.now().strftime("%H:%M:%S")
    clock_label.setText(f"Current Time: {now}")

clock_timer = QTimer()
clock_timer.timeout.connect(update_clock)
clock_timer.start(1000)

if tracks:
    chosen_track = random.choice(tracks)
    track_path = os.path.join(music_dir, chosen_track)
    player.setSource(QUrl.fromLocalFile(track_path))
    player.play()
    fade_in_music()
    now_playing_label.setText(f"Now Playing: {os.path.splitext(chosen_track)[0]}")

def play_random_track():
    if tracks:
        new_track = random.choice(tracks)
        new_path = os.path.join(music_dir, new_track)
        player.setSource(QUrl.fromLocalFile(new_path))
        player.play()
        fade_in_music()
        now_playing_label.setText(f"Now Playing: {os.path.splitext(new_track)[0]}")

player.mediaStatusChanged.connect(
    lambda status: play_random_track() if status == QMediaPlayer.MediaStatus.EndOfMedia else None
)

shadow = QGraphicsDropShadowEffect()
shadow.setBlurRadius(20)
shadow.setColor(shadow_color)
shadow.setOffset(2, 2)
greeting.setGraphicsEffect(shadow)

def create_button(name, icon_path, func):
    btn = QPushButton(name)
    btn.setIcon(QIcon(icon_path))
    btn.setIconSize(QSize(32, 32))
    btn.setFixedSize(200, 100)
    btn.clicked.connect(func)
    btn.setStyleSheet("""
        QPushButton {
            background-color: rgba(0, 0, 0, 180);
            color: white;
            border-radius: 20px;
            font-size: 18px;
        }
        QPushButton:hover {
            background-color: rgba(50, 50, 50, 220);
        }
    """)
    return btn

grid = QGridLayout()
grid.setSpacing(30)

with open("apps.json", "r") as f:
    apps = json.load(f)

row, col = 0, 0
for app_info in apps:
    name = app_info["name"]
    icon = app_info["icon"]
    path = app_info["path"]
    launch_type = app_info["type"]

    def make_launcher(path=path, launch_type=launch_type, name=name):
        def launcher():
            greeting.setText(random.choice(greetings_list))
            if launch_type == "exe":
                os.startfile(path)
            elif launch_type in ("web", "protocol"):
                webbrowser.open(path)

            if "spotify" in path.lower():
                music_color = QColor(186, 85, 211)
                shadow.setColor(music_color)
        return launcher

    btn = create_button(name, icon, make_launcher())
    grid.addWidget(btn, row, col)

    col += 1
    if col > 2:
        row += 1
        col = 0


overlay_layout.addLayout(grid)

container = QWidget(window)
container.setLayout(overlay_layout)
container.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
container.setGeometry(0, 0, 1280, 720)

if "--startup" in sys.argv:
    window.showMinimized()
else:
    window.show()

sys.exit(app.exec())