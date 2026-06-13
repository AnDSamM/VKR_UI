from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QLineEdit,
    QComboBox,
    QMessageBox,
)

from ui.styles import *


class CreateDevicePage(QWidget):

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



        self.title = QLabel("Добавление устройства")

        self.title.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        self.name_input = QLineEdit()

        self.name_input.setPlaceholderText(
            "Название устройства"
        )

        self.name_input.setFixedHeight(50)

        self.icon_box = QComboBox()

        self.icon_box.addItems([
            "💡 Лампа",
            "📺 Телевизор",
            "❄ Кондиционер",
            "🔊 Колонка",
            "📷 Камера",
            "🚪 Замок",
        ])

        self.icon_box.setFixedHeight(50)

        self.save_button = QPushButton(
            "Сохранить устройство"
        )

        self.save_button.setFixedHeight(50)

        self.save_button.clicked.connect(
            self.save_device
        )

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

        layout = QVBoxLayout()

        layout.setContentsMargins(
            50,
            50,
            50,
            50
        )

        layout.setSpacing(20)


        layout.addWidget(self.title)
        layout.addWidget(self.name_input)
        layout.addWidget(self.icon_box)
        layout.addWidget(self.save_button)

        layout.addStretch()

        self.setLayout(layout)

    def save_device(self):

        name = self.name_input.text().strip()

        if not name:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название устройства"
            )

            return

        if len(name) > 30:

            QMessageBox.warning(
                self,
                "Ошибка",
                "Название слишком длинное"
            )

            return

        icon = self.icon_box.currentText()[0]

        self.save_callback(name, icon)

    def reset(self):

        self.name_input.clear()
        self.icon_box.setCurrentIndex(0)