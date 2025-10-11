import sys, os, random, webbrowser, winreg, json
from datetime import datetime
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QGridLayout
from PyQt6.QtGui import QFontDatabase, QFont, QIcon, QColor, QMovie
from PyQt6.QtCore import Qt, QTimer, QUrl, QSize
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput

import design
from design import create_settings_button, open_settings

app = QApplication(sys.argv)
QFontDatabase.addApplicationFont("Press_Start_2P/PressStart2P-Regular.ttf")
app.setFont(QFont("Press Start 2P", 9))

window = QWidget()
window.setWindowTitle("TMinimal Desktop App by Timmy675g")
window.setWindowIcon(QIcon("icons/launcher_icon.png"))
window.setGeometry(100, 100, 1280, 720)

app_name = "DesktopApp"
exe_path = os.path.abspath(__file__)
key = winreg.OpenKey(
    winreg.HKEY_CURRENT_USER,
    r"Software\Microsoft\Windows\CurrentVersion\Run",
    0, winreg.KEY_SET_VALUE
)
winreg.SetValueEx(key, app_name, 0, winreg.REG_SZ, exe_path)
winreg.CloseKey(key)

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

background_label = QLabel(window)
movie = QMovie(background_gif)
background_label.setMovie(movie)
movie.start()
background_label.setScaledContents(True)
background_label.setGeometry(0, 0, 1280, 720)
settings_btn = create_settings_button(window, lambda: open_settings(window, app))
settings_btn.move(20, 20)
settings_btn.raise_()

overlay_layout = QVBoxLayout()
overlay_layout.setSpacing(40)
overlay_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

# Quote
def load_random_quote():
    try:
        with open("quotes.json", "r", encoding="utf-8") as f:
            quotes = json.load(f)
            return random.choice(quotes)
    except:
        return "“Quote unavailable.”"

quote_label = QLabel(f"💬 {load_random_quote()}")
quote_label.setWordWrap(True)
quote_label.setStyleSheet("color: white; font-style: italic; font-size: 14px;")
quote_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
overlay_layout.addWidget(quote_label)

# Greeting
start_msg = "Good Morning, Timmy!" if hour < 12 else "Good Afternoon, Timmy!" if hour < 18 else "Good Evening, Timmy!"
greeting = QLabel(start_msg)
greeting.setFont(QFont("Press Start 2P", 14))
greeting.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 28px;
""")
greeting.setAlignment(Qt.AlignmentFlag.AlignCenter)
design.create_shadow(greeting, shadow_color)
overlay_layout.addWidget(greeting)

# Clock
clock_label = QLabel()
clock_label.setFont(QFont("Press Start 2P", 10))
clock_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
clock_label.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 22px;
""")
overlay_layout.addWidget(clock_label)

def update_clock():
    now = datetime.now().strftime("%H:%M:%S")
    clock_label.setText(f"Current Time: {now}")

clock_timer = QTimer()
clock_timer.timeout.connect(update_clock)
clock_timer.start(1000)

audio_output = QAudioOutput()
player = QMediaPlayer()
player.setAudioOutput(audio_output)
audio_output.setVolume(40)
target_volume = 50

music_dir = os.path.join(os.path.dirname(__file__), "music")
tracks = [f for f in os.listdir(music_dir) if f.endswith(".mp3")]

fade_timer = QTimer()
fade_timer.setInterval(100)

def fade_in_music():
    global fade_timer
    try:
        fade_timer.timeout.disconnect()
    except:
        pass
    def step():
        vol = audio_output.volume()
        if vol < target_volume:
            vol += 5
            audio_output.setVolume(vol)
        else:
            fade_timer.stop()
    fade_timer.timeout.connect(step)
    fade_timer.start()

def fade_out_music(callback=None):
    global fade_timer
    try:
        fade_timer.timeout.disconnect()
    except:
        pass
    def step():
        vol = audio_output.volume()
        if vol > 0:
            vol -= 5
            audio_output.setVolume(vol)
        else:
            fade_timer.stop()
            if callback:
                callback()
    fade_timer.timeout.connect(step)
    fade_timer.start()

now_playing_label = QLabel("Now Playing: Nothing")
now_playing_label.setFont(QFont("Press Start 2P", 10))
now_playing_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
now_playing_label.setStyleSheet(f"""
    color: {'#FFD700' if hour < 12 else '#FFA500' if hour < 18 else '#87CEEB'};
    font-weight: bold;
    font-size: 20px;
""")
overlay_layout.addWidget(now_playing_label)

if tracks:
    chosen_track = random.choice(tracks)
    player.setSource(QUrl.fromLocalFile(os.path.join(music_dir, chosen_track)))
    player.play()
    fade_in_music()
    now_playing_label.setText(f"Now Playing: {os.path.splitext(chosen_track)[0]}")

def play_random_track():
    if tracks:
        new_track = random.choice(tracks)
        player.setSource(QUrl.fromLocalFile(os.path.join(music_dir, new_track)))
        player.play()
        fade_in_music()
        now_playing_label.setText(f"Now Playing: {os.path.splitext(new_track)[0]}")

player.mediaStatusChanged.connect(lambda status: play_random_track() if status == QMediaPlayer.MediaStatus.EndOfMedia else None)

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
            greeting.setText(random.choice([
                "This again? Sure i guess",
                "Nice choice!",
                "Alright, firing it up!",
                "Let's make today.. Productive?",
                "Excellent pick!"
            ]))
            if launch_type == "exe":
                os.startfile(path)
            elif launch_type in ("web", "protocol"):
                webbrowser.open(path)
            if "spotify" in path.lower():
                design.create_shadow(greeting, QColor(186, 85, 211))
        return launcher

    btn = design.create_button(name, icon, make_launcher())
    grid.addWidget(btn, row, col)
    col += 1
    if col > 2:
        row += 1
        col = 0

overlay_layout.addLayout(grid)

def open_settings():
    print("Settings clicked!")

settings_btn = design.create_button("", "icons/setting.png", lambda: design.settings_dialog(window, app))
settings_btn.setParent(window)
settings_btn.move(20, 20)

hover_label = design.create_hover_label("Settings", window, 20, 70)

def enterEvent(event):
    hover_label.show()
def leaveEvent(event):
    hover_label.hide()

settings_btn.enterEvent = enterEvent
settings_btn.leaveEvent = leaveEvent

container = QWidget(window)
container.setLayout(overlay_layout)
container.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
container.setGeometry(0, 0, 1280, 720)

if "--startup" in sys.argv:
    window.showMinimized()
else:
    window.show()

sys.exit(app.exec())
