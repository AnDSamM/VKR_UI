from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
)

from ui.styles import *


class CalibrationPage(QWidget):

    def __init__(self, create_callback, go_home_callback):
        super().__init__()

        self.create_callback = create_callback
        self.go_home_callback = go_home_callback

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # =========================
        # TOP BAR (title + back button)
        # =========================

        top_layout = QHBoxLayout()

        self.title = QLabel("Профили калибровок")
        self.title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)






        # =========================
        # Create button
        # =========================

        self.create_button = QPushButton("+ Создать новый профиль")
        self.create_button.setFixedHeight(55)
        self.create_button.clicked.connect(self.create_callback)

        self.create_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {DARK_PURPLE};
                border: none;
                border-radius: 14px;
                color: white;
                font-size: 16px;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {PURPLE};
            }}
        """)

        layout.addLayout(top_layout)
        layout.addWidget(self.create_button)
        layout.addStretch()

        self.setLayout(layout)

    def add_profile_widget(self, widget):
        self.layout().insertWidget(
            self.layout().count() - 1,
            widget
        )