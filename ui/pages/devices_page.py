from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QScrollArea,
)

from ui.styles import *


class DevicesPage(QWidget):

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

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
            color: white;
        """)

        # =========================
        # TITLE
        # =========================

        self.title = QLabel("📱 Устройства")

        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)

        self.title.setFont(title_font)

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
        # ADD DEVICE BUTTON
        # =========================

        self.add_device_button = QPushButton(
            "+ Добавить устройство"
        )

        self.add_device_button.setFixedHeight(55)

        self.add_device_button.clicked.connect(
            self.create_device_callback
        )

        self.add_device_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PURPLE};
                border: none;
                border-radius: 15px;
                color: white;
                font-size: 16px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {PURPLE_HOVER};
            }}
        """)

        # =========================
        # DEVICES LAYOUT
        # =========================

        self.devices_layout = QVBoxLayout()

        self.devices_layout.setSpacing(15)

        self.devices_layout.setAlignment(
            Qt.AlignTop
        )

        # =========================
        # SCROLL AREA
        # =========================

        scroll_widget = QWidget()

        scroll_widget.setLayout(
            self.devices_layout
        )

        self.scroll = QScrollArea()

        self.scroll.setWidgetResizable(True)

        self.scroll.setWidget(scroll_widget)

        self.scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
        """)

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

        layout.setSpacing(20)

        layout.addWidget(self.back_button)
        layout.addWidget(self.title)
        layout.addWidget(self.add_device_button)
        layout.addWidget(self.scroll)

        self.setLayout(layout)

    # =========================
    # ADD DEVICE
    # =========================

    def add_device_widget(self, widget):

        self.devices_layout.addWidget(widget)

    # =========================
    # CLEAR DEVICES
    # =========================

    def clear_devices(self):

        while self.devices_layout.count():

            item = self.devices_layout.takeAt(0)

            widget = item.widget()

            if widget:
                widget.deleteLater()