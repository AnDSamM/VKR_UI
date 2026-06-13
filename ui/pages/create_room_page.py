from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QLineEdit,
    QMessageBox,
)

from ui.styles import *


class CreateRoomPage(QWidget):

    def __init__(
        self,
        save_callback,
        back_callback
    ):
        super().__init__()

        self.save_callback = save_callback
        self.back_callback = back_callback

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
        """)

        # =========================
        # BACK BUTTON
        # =========================

        self.back_button = QPushButton("←")

        self.back_button.setFixedSize(50, 50)

        self.back_button.clicked.connect(
            self.back_callback
        )

        self.back_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border-radius: 25px;
                color: white;
                border: none;
                font-size: 20px;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)

        # =========================
        # TITLE
        # =========================

        self.title = QLabel("Создание комнаты")

        self.title.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        # =========================
        # INPUT
        # =========================

        self.name_input = QLineEdit()

        self.name_input.setPlaceholderText(
            "Введите название комнаты"
        )

        self.name_input.setFixedHeight(50)

        self.name_input.setStyleSheet(f"""
            QLineEdit {{
                background-color: {SETTINGS_BG};
                border: 2px solid {TOPBAR_BORDER};
                border-radius: 12px;
                color: white;
                padding-left: 15px;
                font-size: 15px;
            }}

            QLineEdit:focus {{
                border: 2px solid {PURPLE};
            }}
        """)

        # =========================
        # SAVE BUTTON
        # =========================

        self.save_button = QPushButton(
            "Сохранить"
        )

        self.save_button.setFixedHeight(50)

        self.save_button.clicked.connect(
            self.save_room
        )

        # ФИОЛЕТОВАЯ КНОПКА
        self.save_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PURPLE};
                border: none;
                border-radius: 12px;
                color: white;
                font-size: 16px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {PURPLE_HOVER};
            }}
        """)

        # =========================
        # LAYOUT
        # =========================

        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignTop)

        layout.setContentsMargins(
            50,
            50,
            50,
            50
        )

        layout.setSpacing(20)

        layout.addWidget(self.back_button)

        layout.addWidget(self.title)

        layout.addWidget(self.name_input)

        layout.addWidget(self.save_button)

        layout.addStretch()

        self.setLayout(layout)

    # =========================
    # SAVE ROOM
    # =========================

    def save_room(self):

        name = self.name_input.text().strip()

        # Пустое название
        if not name:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название комнаты"
            )

            return

        # Слишком длинное название
        if len(name) > 30:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Название слишком длинное"
            )

            return

        # Только пробелы
        if name.isspace():

            QMessageBox.warning(
                self,
                "Ошибка",
                "Некорректное название"
            )

            return

        self.save_callback(name)

    # =========================
    # RESET PAGE
    # =========================

    def reset(self):

        self.name_input.clear()