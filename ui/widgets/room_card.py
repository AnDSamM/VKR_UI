from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)

from ui.styles import *


class RoomCard(QWidget):

    def __init__(
        self,
        room_name,
        delete_callback,
        open_callback
    ):
        super().__init__()

        self.room_name = room_name
        self.delete_callback = delete_callback
        self.open_callback = open_callback
        self.setFixedHeight(80)

        self.setStyleSheet(f"""
            background-color: {SETTINGS_BG};
            border-radius: 15px;
        """)

        self.name_label = QLabel(room_name)

        self.name_label.setStyleSheet("""
            color: white;
            font-size: 16px;
            font-weight: bold;
        """)

        self.delete_button = QPushButton("✕")

        self.delete_button.setFixedSize(40, 40)

        self.delete_button.setCursor(Qt.PointingHandCursor)

        self.delete_button.setStyleSheet("""
            QPushButton {
                background-color: #B00020;
                border: none;
                border-radius: 20px;
                color: white;
                font-size: 16px;
            }

            QPushButton:hover {
                background-color: #D00030;
            }
        """)

        self.delete_button.clicked.connect(
            self.delete_room
        )

        layout = QHBoxLayout()

        layout.setContentsMargins(20, 0, 20, 0)

        layout.addWidget(self.name_label)

        layout.addStretch()

        layout.addWidget(self.delete_button)

        self.setLayout(layout)

    def delete_room(self):

        msg = QMessageBox(self)

        msg.setWindowTitle("Удаление")

        msg.setText(
            f"Удалить комнату '{self.room_name}'?"
        )

        msg.setStandardButtons(
            QMessageBox.Yes | QMessageBox.No
        )

        result = msg.exec()

        if result == QMessageBox.Yes:
            self.delete_callback(self)

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.open_callback(self.room_name)