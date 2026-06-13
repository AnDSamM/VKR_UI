from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)

from ui.styles import *


class DeviceCard(QWidget):

    def __init__(
        self,
        device_name,
        icon,
        delete_callback
    ):
        super().__init__()

        self.device_name = device_name
        self.icon = icon
        self.delete_callback = delete_callback

        self.setFixedHeight(80)

        self.setStyleSheet(f"""
            background-color: {TOPBAR_COLOR};
            border-radius: 15px;
        """)

        # =========================
        # DEVICE LABEL
        # =========================

        self.label = QLabel(
            f"{icon}  {device_name}"
        )

        self.label.setStyleSheet("""
            color: white;
            font-size: 18px;
            font-weight: bold;
        """)

        # =========================
        # DELETE BUTTON
        # =========================

        self.delete_button = QPushButton("✕")

        self.delete_button.setFixedSize(40, 40)

        self.delete_button.clicked.connect(
            self.delete_device
        )

        self.delete_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 20px;
                color: white;
                font-size: 16px;
            }}

            QPushButton:hover {{
                background-color: #aa3333;
            }}
        """)

        # =========================
        # LAYOUT
        # =========================

        layout = QHBoxLayout()

        layout.setContentsMargins(
            20,
            10,
            20,
            10
        )

        layout.addWidget(self.label)
        layout.addStretch()
        layout.addWidget(self.delete_button)

        self.setLayout(layout)

    def delete_device(self):

        msg = QMessageBox(self)

        msg.setWindowTitle("Удаление")

        msg.setText(
            f"Удалить устройство '{self.device_name}'?"
        )

        msg.setStandardButtons(
            QMessageBox.Yes | QMessageBox.No
        )

        result = msg.exec()

        if result == QMessageBox.Yes:

            self.delete_callback(self)