from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
)

from ui.buttons import TopBarButton
from ui.styles import *


class TopBar(QWidget):

    def __init__(self, parent=None):
        super().__init__()

        self.parent = parent

        self.setFixedHeight(60)

        self.setStyleSheet(f"""
            background-color: {TOPBAR_COLOR};
            border-bottom: 1px solid {TOPBAR_BORDER};
        """)

        # =========================
        # TITLE
        # =========================

        self.title_label = QLabel("NeuroHome")

        font = QFont()
        font.setPointSize(14)
        font.setBold(True)

        self.title_label.setFont(font)

        # =========================
        # PROFILE LABEL (NEW)
        # =========================

        self.profile_label = QLabel("No profile")

        self.profile_label.setStyleSheet("""
            color: #aaaaaa;
            font-size: 12px;
            margin-left: 10px;
        """)

        # =========================
        # WINDOW BUTTONS
        # =========================

        self.minimize_button = TopBarButton("—")
        self.maximize_button = TopBarButton("□")
        self.close_button = TopBarButton("✕")

        self.close_button.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                color: white;
                font-size: 16px;
            }}

            QPushButton:hover {{
                background-color: {CLOSE_RED};
                border-radius: 8px;
            }}
        """)

        # =========================
        # SIGNALS
        # =========================

        self.minimize_button.clicked.connect(
            self.parent.showMinimized
        )

        self.maximize_button.clicked.connect(
            self.parent.toggle_maximize
        )

        self.close_button.clicked.connect(
            self.parent.close
        )

        # =========================
        # LAYOUT
        # =========================

        layout = QHBoxLayout()
        layout.setContentsMargins(20, 0, 10, 0)

        layout.addWidget(self.title_label)
        layout.addWidget(self.profile_label)  # ← NEW
        layout.addStretch()

        layout.addWidget(self.minimize_button)
        layout.addWidget(self.maximize_button)
        layout.addWidget(self.close_button)

        self.setLayout(layout)

    # =========================
    # PROFILE API
    # =========================

    def set_profile_name(self, name: str):

        self.profile_label.setText(name)