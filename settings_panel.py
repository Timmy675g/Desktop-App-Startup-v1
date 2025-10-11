# settings_panel.py
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QPushButton, QSlider
from PyQt6.QtCore import Qt

def open_settings(window, app, app_settings, audio_output, press_start_family, monocraft_family, settings_module):
    dialog = QDialog(window)
    dialog.setWindowTitle("Settings")
    dialog.setFixedSize(400, 400)
    layout = QVBoxLayout()
    layout.setAlignment(Qt.AlignmentFlag.AlignTop)
    layout.setSpacing(20)

    layout.addWidget(QLabel("Choose Font:"))
    btn_press_start = QPushButton("Press Start 2P")
    btn_monocraft = QPushButton("Monocraft")

    def set_press_start():
        app.setFont(btn_press_start.font())
        app_settings["font"] = "Press Start 2P"
        settings_module.save_settings(app_settings)

    def set_monocraft():
        app.setFont(btn_monocraft.font())
        app_settings["font"] = "Monocraft"
        settings_module.save_settings(app_settings)

    btn_press_start.clicked.connect(set_press_start)
    btn_monocraft.clicked.connect(set_monocraft)
    layout.addWidget(btn_press_start)
    layout.addWidget(btn_monocraft)

    # Volume slider
    layout.addWidget(QLabel("Music Volume:"))
    volume_slider = QSlider(Qt.Orientation.Horizontal)
    volume_slider.setMinimum(0)
    volume_slider.setMaximum(100)
    volume_slider.setValue(app_settings.get("volume", 50))

    def volume_changed(val):
        if audio_output:
            audio_output.setVolume(val)
        app_settings["volume"] = val
        settings_module.save_settings(app_settings)

    volume_slider.valueChanged.connect(volume_changed)
    layout.addWidget(volume_slider)

    dialog.setLayout(layout)
    dialog.exec()
