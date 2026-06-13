from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QPushButton

from ui.styles import *


class PowerButton(QPushButton):

    def __init__(self):
        super().__init__("ВКЛ")

        self.is_on = False

        self.setFixedSize(180, 180)
        self.setCursor(Qt.PointingHandCursor)

        font = QFont()
        font.setPointSize(20)
        font.setBold(True)

        self.setFont(font)

        self.update_style()

    def toggle_state(self):

        self.is_on = not self.is_on

        if self.is_on:
            self.setText("ВЫКЛ")

        else:
            self.setText("ВКЛ")

        self.update_style()

    def update_style(self):

        if self.is_on:
            bg_color = PURPLE
            hover = PURPLE_HOVER

        else:
            bg_color = DARK_PURPLE
            hover = DARK_PURPLE_HOVER

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg_color};
                border: none;
                border-radius: 90px;
                color: white;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {hover};
            }}
        """)


class SettingsButton(QPushButton):

    def __init__(self):
        super().__init__("⚙")

        self.setFixedSize(50, 50)
        self.setCursor(Qt.PointingHandCursor)

        font = QFont()
        font.setPointSize(18)

        self.setFont(font)

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 25px;
                color: white;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)


class TopBarButton(QPushButton):

    def __init__(self, text):
        super().__init__(text)

        self.setFixedSize(45, 35)
        self.setCursor(Qt.PointingHandCursor)

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                color: white;
                font-size: 16px;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
                border-radius: 8px;
            }}
        """)

class MenuButton(QPushButton):

    def __init__(self):
        super().__init__("☰")

        self.setFixedSize(50, 50)

        self.setCursor(Qt.PointingHandCursor)

        font = QFont()
        font.setPointSize(18)

        self.setFont(font)

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 25px;
                color: white;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)