from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)

from ui.buttons import PowerButton


class HomePage(QWidget):

    def __init__(self):
        super().__init__()

        self.timer_label = QLabel("00:00:00")

        self.timer_label.setAlignment(Qt.AlignCenter)

        font = QFont()
        font.setPointSize(28)
        font.setBold(True)

        self.timer_label.setFont(font)

        self.power_button = PowerButton()

        layout = QVBoxLayout()

        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(30)

        layout.addWidget(self.timer_label)
        layout.addWidget(self.power_button)

        self.setLayout(layout)
    def set_timer_visible(self, visible: bool):

        if visible:
            self.timer_label.show()
        else:
            self.timer_label.hide()
            self.timer_label.setText("00:00:00")