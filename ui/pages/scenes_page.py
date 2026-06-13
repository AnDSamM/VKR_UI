from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton,
    QScrollArea,
)

from ui.styles import *
from ui.widgets.room_card import RoomCard


class ScenesPage(QWidget):

    def __init__(
        self,
        create_room_callback,
        back_callback,
        open_room_callback
    ):
        super().__init__()

        self.create_room_callback = (
            create_room_callback
        )

        self.back_callback = back_callback

        self.open_room_callback = (
            open_room_callback
        )

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
            color: white;
        """)

        # =========================
        # TITLE
        # =========================

        self.title = QLabel("🎬 Сцены")

        title_font = QFont()
        title_font.setPointSize(28)
        title_font.setBold(True)

        self.title.setFont(title_font)

        self.title.setAlignment(
            Qt.AlignLeft
        )

        # =========================
        # ADD ROOM BUTTON
        # =========================

        self.add_room_button = QPushButton(
            "+ Добавить комнату"
        )

        self.add_room_button.setFixedHeight(55)

        self.add_room_button.setCursor(
            Qt.PointingHandCursor
        )

        self.add_room_button.clicked.connect(
            self.create_room_callback
        )

        self.add_room_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {PURPLE};
                border: none;
                border-radius: 15px;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding-left: 15px;
                padding-right: 15px;
            }}

            QPushButton:hover {{
                background-color: {PURPLE_HOVER};
            }}
        """)

        # =========================
        # ROOMS LAYOUT
        # =========================

        self.rooms_layout = QVBoxLayout()

        self.rooms_layout.setSpacing(15)

        self.rooms_layout.setAlignment(
            Qt.AlignTop
        )

        # =========================
        # SCROLL AREA
        # =========================

        scroll_widget = QWidget()

        scroll_widget.setLayout(
            self.rooms_layout
        )

        self.scroll = QScrollArea()

        self.scroll.setWidgetResizable(True)

        self.scroll.setWidget(scroll_widget)

        self.scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }

            QScrollBar:vertical {
                border: none;
                background: #1B1528;
                width: 10px;
                margin: 0px;
            }

            QScrollBar::handle:vertical {
                background: #512DA8;
                border-radius: 5px;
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

        layout.addWidget(self.title)

        layout.addWidget(
            self.add_room_button
        )

        layout.addWidget(self.scroll)

        self.setLayout(layout)

    # =========================
    # ADD ROOM CARD
    # =========================

    def add_room(
        self,
        room_name,
        delete_callback
    ):

        room_card = RoomCard(
            room_name,
            delete_callback,
            self.open_room_callback
        )

        self.rooms_layout.addWidget(
            room_card
        )

    # =========================
    # ADD READY WIDGET
    # =========================

    def add_room_widget(self, widget):

        self.rooms_layout.addWidget(widget)