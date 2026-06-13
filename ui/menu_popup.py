from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QVBoxLayout,
)

from ui.styles import *


class MenuPopup(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFixedWidth(260)

        self.setStyleSheet(f"""
            background-color: {TOPBAR_COLOR};
            border-left: 1px solid {TOPBAR_BORDER};
        """)

        self.layout = QVBoxLayout()

        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(15)

        # =========================
        # Buttons
        # =========================

        self.home_btn = self.create_button(
            "🏠 Главная"
        )

        self.calibration_btn = self.create_button(
            "📊 Профили калибровок"
        )

        self.scenes_btn = self.create_button(
            "🎬 Сцены"
        )

        self.settings_btn = self.create_button(
            "⚙ Настройки"
        )

        # =========================
        # Layout
        # =========================

        self.layout.addWidget(self.home_btn)

        self.layout.addWidget(
            self.calibration_btn
        )

        self.layout.addWidget(
            self.scenes_btn
        )

        self.layout.addWidget(
            self.settings_btn
        )

        self.layout.addStretch()

        self.setLayout(self.layout)

    def create_button(self, text):

        button = QPushButton(text)

        button.setCursor(Qt.PointingHandCursor)

        button.setFixedHeight(55)

        button.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 12px;
                color: white;
                text-align: left;
                padding-left: 20px;
                font-size: 15px;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)

        return button