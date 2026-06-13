from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QLabel,
    QMessageBox,
)

from ui.styles import *


class CreateProfilePage(QWidget):

    def __init__(self, save_callback, back_callback, calibration_callback):
        super().__init__()

        self.save_callback = save_callback
        self.back_callback = back_callback
        self.calibration_callback = calibration_callback

        self.is_calibrated = False

        # =========================
        # BACK BUTTON (TOP LEFT)
        # =========================

        self.back_button = QPushButton("←")
        self.back_button.setFixedSize(45, 45)
        self.back_button.setCursor(Qt.PointingHandCursor)

        self.back_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 10px;
                color: white;
                font-size: 18px;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)

        self.back_button.clicked.connect(self.back_callback)

        # =========================
        # TITLE INPUT
        # =========================

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Название профиля")

        self.name_input.setStyleSheet("""
            padding: 10px;
            font-size: 14px;
            border-radius: 8px;
        """)

        # =========================
        # CALIBRATE BUTTON
        # =========================

        self.calibrate_button = QPushButton("Пройти калибровку")
        self.calibrate_button.setFixedHeight(50)

        self.calibrate_button.clicked.connect(self.finish_calibration)

        self.calibrate_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {DARK_PURPLE};
                color: white;
                border-radius: 10px;
                font-size: 14px;
            }}

            QPushButton:hover {{
                background-color: {PURPLE};
            }}
        """)

        # =========================
        # SAVE BUTTON (DISABLED INIT)
        # =========================

        self.save_button = QPushButton("Сохранить профиль")
        self.save_button.setFixedHeight(50)

        self.save_button.setEnabled(False)

        self.update_save_button_style()

        self.save_button.clicked.connect(self.save_profile)

        # =========================
        # LAYOUT
        # =========================

        top_layout = QHBoxLayout()
        top_layout.addWidget(self.back_button)
        top_layout.addStretch()

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        layout.addLayout(top_layout)
        layout.addWidget(QLabel("Создание профиля"))
        layout.addWidget(self.name_input)
        layout.addWidget(self.calibrate_button)
        layout.addWidget(self.save_button)
        layout.addStretch()

        self.setLayout(layout)

    # =========================
    # CALIBRATION DONE
    # =========================

    def finish_calibration(self):

        self.is_calibrated = True

        self.save_button.setEnabled(True)
        self.update_save_button_style()

        # =========================
        # SUCCESS POPUP
        # =========================

        msg = QMessageBox(self)
        msg.setWindowTitle("Готово")
        msg.setText("Калибровка успешно завершена")
        msg.setIcon(QMessageBox.Information)
        msg.exec()

    # =========================
    # SAVE STYLE
    # =========================

    def update_save_button_style(self):

        if self.save_button.isEnabled():

            self.save_button.setStyleSheet(f"""
                QPushButton {{
                    background-color: {DARK_PURPLE};
                    color: white;
                    border-radius: 10px;
                    font-size: 14px;
                }}

                QPushButton:hover {{
                    background-color: {PURPLE};
                }}
            """)

        else:

            self.save_button.setStyleSheet("""
                QPushButton {
                    background-color: #444444;
                    color: #888888;
                    border-radius: 10px;
                    font-size: 14px;
                }
            """)

    def reset(self):

        self.name_input.clear()

        self.is_calibrated = False

        self.save_button.setEnabled(False)

        self.update_save_button_style()

    # =========================
    # SAVE PROFILE
    # =========================

    def save_profile(self):

        if not self.is_calibrated:
            return

        name = self.name_input.text().strip()

        if not name:
            return

        self.save_callback(name)