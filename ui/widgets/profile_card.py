from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)

from ui.styles import *


class ProfileCard(QWidget):

    def __init__(
        self,
        profile_name,
        delete_callback,
        select_callback,
        is_selected=False
    ):
        super().__init__()

        self.profile_name = profile_name
        self.delete_callback = delete_callback
        self.select_callback = select_callback

        self.is_selected = is_selected

        self.setFixedHeight(80)

        self.setStyleSheet(f"""
            background-color: {TOPBAR_COLOR};
            border-radius: 14px;
        """)

        # =========================
        # NAME
        # =========================

        self.name_label = QLabel(profile_name)
        self.name_label.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
        """)

        # =========================
        # SELECT BUTTON
        # =========================

        self.select_button = QPushButton()
        self.select_button.setFixedSize(110, 35)
        self.select_button.setCursor(Qt.PointingHandCursor)

        self.select_button.clicked.connect(self.select_profile)

        # =========================
        # DELETE BUTTON
        # =========================

        self.delete_button = QPushButton("✕")
        self.delete_button.setFixedSize(40, 40)
        self.delete_button.setCursor(Qt.PointingHandCursor)

        self.delete_button.clicked.connect(self.confirm_delete)

        # =========================
        # LAYOUT
        # =========================

        layout = QHBoxLayout()
        layout.setContentsMargins(20, 0, 20, 0)

        layout.addWidget(self.name_label)
        layout.addStretch()
        layout.addWidget(self.select_button)
        layout.addWidget(self.delete_button)

        self.setLayout(layout)

        self.update_button()

    # =========================
    # BUTTON STATE
    # =========================

    def update_button(self):

        if self.is_selected:

            self.select_button.setText("Выбрано")
            self.select_button.setEnabled(False)

            self.select_button.setStyleSheet(f"""
                QPushButton {{
                    background-color: #444444;
                    border: none;
                    border-radius: 8px;
                    color: #bbbbbb;
                }}
            """)

        else:

            self.select_button.setText("Выбрать")
            self.select_button.setEnabled(True)

            self.select_button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {DARK_PURPLE};
                    border: none;
                    border-radius: 8px;
                    color: white;
                }}

                QPushButton:hover {{
                    background-color: {PURPLE};
                }}
            """)

    # =========================
    # SELECT
    # =========================

    def select_profile(self):

        self.select_callback(self.profile_name)

    # =========================
    # SET STATE FROM OUTSIDE
    # =========================

    def set_selected(self, value: bool):

        self.is_selected = value
        self.update_button()

    # =========================
    # DELETE
    # =========================

    def confirm_delete(self):

        reply = QMessageBox.question(
            self,
            "Удаление",
            f"Удалить профиль '{self.profile_name}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.delete_callback(self)