from PyQt6.QtWidgets import QPushButton, QGraphicsDropShadowEffect, QDialog, QVBoxLayout, QLabel, QComboBox
from PyQt6.QtGui import QIcon, QFont, QColor
from PyQt6.QtCore import QSize, Qt


def create_button(name, icon_path, func):
    btn = QPushButton(name)
    btn.setIcon(QIcon(icon_path))
    btn.setIconSize(QSize(32, 32))
    btn.setFixedSize(200, 100)
    btn.clicked.connect(func)
    btn.setStyleSheet("""
        QPushButton {
            background-color: rgba(0,0,0,180);
            color: white;
            border-radius: 20px;
            font-size: 18px;
        }
        QPushButton:hover {
            background-color: rgba(50,50,50,220);
        }
    """)
    return btn


def create_shadow(widget, color):
    shadow = QGraphicsDropShadowEffect()
    shadow.setBlurRadius(20)
    shadow.setColor(color)
    shadow.setOffset(2, 2)
    widget.setGraphicsEffect(shadow)


def create_hover_label(text, parent, x, y):
    label = QLabel(text, parent)
    label.setStyleSheet("""
        color: white;
        font-weight: bold;
        background-color: rgba(0,0,0,180);
        padding: 3px 8px;
        border-radius: 5px;
    """)
    label.adjustSize()
    label.move(x, y)
    label.hide()
    return label


def create_settings_button(parent, func):
    btn = QPushButton(parent)
    btn.setIcon(QIcon("icons/settings_icon.png"))
    btn.setIconSize(QSize(40, 40))
    btn.setFixedSize(50, 50)
    btn.setStyleSheet("""
        QPushButton {
            background-color: transparent;
            border: none;
        }
        QPushButton:hover {
            background-color: rgba(255,255,255,0.15);
            border-radius: 10px;
        }
    """)
    btn.clicked.connect(func)
    return btn


def open_settings(parent, app):
    dialog = QDialog(parent)
    dialog.setWindowTitle("Settings")
    dialog.setFixedSize(300, 200)

    layout = QVBoxLayout()

    layout.addWidget(QLabel("Choose Font:"))
    font_combo = QComboBox()
    font_combo.addItems(["Press Start 2P", "Monocraft"])
    layout.addWidget(font_combo)

    apply_btn = QPushButton("Apply")
    def apply_settings():
        chosen = font_combo.currentText()
        app.setFont(QFont(chosen, 9))
        dialog.close()
    apply_btn.clicked.connect(apply_settings)
    layout.addWidget(apply_btn)

    dialog.setLayout(layout)
    dialog.exec()
