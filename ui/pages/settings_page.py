from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton,
    QHBoxLayout,
)

from ui.styles import *


class SettingsPage(QWidget):

    def __init__(self, theme_callback):
        super().__init__()

        self.theme_callback = theme_callback

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
            color: white;
        """)

        # =========================
        # TITLE
        # =========================

        self.title = QLabel("⚙ Настройки")

        font = QFont()
        font.setPointSize(28)
        font.setBold(True)

        self.title.setFont(font)

        # =========================
        # SUBTITLE
        # =========================

        self.subtitle = QLabel(
            "Цвет интерфейса"
        )

        self.subtitle.setStyleSheet("""
            font-size: 18px;
            color: #bbbbbb;
        """)

        # =========================
        # THEME BUTTONS
        # =========================

        self.purple_btn = self.create_theme_button(
            "Фиолетовая",
            "#6C3BFF"
        )

        self.blue_btn = self.create_theme_button(
            "Синяя",
            "#2196F3"
        )

        self.green_btn = self.create_theme_button(
            "Зелёная",
            "#43A047"
        )

        self.red_btn = self.create_theme_button(
            "Красная",
            "#E53935"
        )

        self.orange_btn = self.create_theme_button(
            "Оранжевая",
            "#FB8C00"
        )

        # =========================
        # SIGNALS
        # =========================

        self.purple_btn.clicked.connect(
            lambda: self.theme_callback(
                "#6C3BFF",
                "#7C4DFF"
            )
        )

        self.blue_btn.clicked.connect(
            lambda: self.theme_callback(
                "#2196F3",
                "#42A5F5"
            )
        )

        self.green_btn.clicked.connect(
            lambda: self.theme_callback(
                "#43A047",
                "#66BB6A"
            )
        )

        self.red_btn.clicked.connect(
            lambda: self.theme_callback(
                "#E53935",
                "#EF5350"
            )
        )

        self.orange_btn.clicked.connect(
            lambda: self.theme_callback(
                "#FB8C00",
                "#FFA726"
            )
        )

        # =========================
        # BUTTONS LAYOUT
        # =========================

        buttons_layout = QVBoxLayout()

        buttons_layout.setSpacing(15)

        buttons_layout.addWidget(
            self.purple_btn
        )

        buttons_layout.addWidget(
            self.blue_btn
        )

        buttons_layout.addWidget(
            self.green_btn
        )

        buttons_layout.addWidget(
            self.red_btn
        )

        buttons_layout.addWidget(
            self.orange_btn
        )

        # =========================
        # MAIN LAYOUT
        # =========================

        layout = QVBoxLayout()

        layout.setContentsMargins(
            40,
            30,
            40,
            30
        )

        layout.setSpacing(25)

        layout.addWidget(self.title)
        layout.addWidget(self.subtitle)

        layout.addLayout(buttons_layout)

        layout.addStretch()

        self.setLayout(layout)

    # =========================
    # CREATE BUTTON
    # =========================

    def create_theme_button(
        self,
        text,
        color
    ):

        button = QPushButton(text)

        button.setFixedHeight(55)

        button.setCursor(
            Qt.PointingHandCursor
        )

        button.setStyleSheet(f"""
            QPushButton {{
                background-color: {color};
                border: none;
                border-radius: 15px;
                color: white;
                font-size: 16px;
                font-weight: bold;
                text-align: left;
                padding-left: 20px;
            }}

            QPushButton:hover {{
                opacity: 0.9;
            }}
        """)

        return button