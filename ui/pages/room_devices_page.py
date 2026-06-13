from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
)

from ui.styles import *


class RoomDevicesPage(QWidget):

    def __init__(
        self,
        create_device_callback,
        back_callback
    ):
        super().__init__()

        self.create_device_callback = (
            create_device_callback
        )

        self.back_callback = back_callback

        self.layout = QVBoxLayout()

        self.layout.setContentsMargins(
            50,
            50,
            50,
            50
        )

        self.layout.setSpacing(20)



        self.title = QLabel("Устройства комнаты")

        self.title.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        self.add_button = QPushButton(
            "+ Добавить устройство"
        )

        self.add_button.setFixedHeight(55)

        self.add_button.clicked.connect(
            self.create_device_callback
        )

        self.add_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PURPLE};
                border: none;
                border-radius: 14px;
                color: white;
                font-size: 16px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {PURPLE_HOVER};
            }}
        """)


        self.layout.addWidget(self.title)
        self.layout.addWidget(self.add_button)
        self.layout.addStretch()

        self.setLayout(self.layout)

    def add_device_widget(self, widget):

        self.layout.insertWidget(
            self.layout.count() - 1,
            widget
        )