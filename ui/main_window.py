from PySide6.QtCore import (
    Qt,
    QPoint,
    QTimer,
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QStackedLayout,
    QPushButton,
    QMessageBox,
)

from ui.buttons import (
    MenuButton,
)

from ui.topbar import TopBar

from ui.styles import *

from ui.menu_popup import MenuPopup

from ui.pages.home_page import HomePage
from ui.pages.calibration_page import CalibrationPage
from ui.pages.scenes_page import ScenesPage
from ui.pages.settings_page import SettingsPage
from ui.pages.create_profile_page import (
    CreateProfilePage
)
from ui.pages.create_room_page import (
    CreateRoomPage
)

from ui.pages.room_devices_page import (
    RoomDevicesPage
)


from ui.widgets.device_card import (
    DeviceCard
)

from ui.pages.create_device_page import (
    CreateDevicePage
)

from ui.pages.devices_page import DevicesPage

from ui.widgets.profile_card import (
    ProfileCard
)

from ui.widgets.room_card import RoomCard

from core.room_manager import RoomManager
from core.device_manager import DeviceManager
from core.timer_manager import TimerManager
from core.profile_manager import ProfileManager

class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        # =========================
        # Window
        # =========================

        self.setWindowFlags(
            Qt.FramelessWindowHint
        )

        self.resize(1400, 900)

        self.setStyleSheet(f"""
            background-color: {BACKGROUND_COLOR};
            color: white;
        """)

        self.old_position = QPoint()

        # =========================
        # STATE
        # =========================

        self.active_profile = None
        self.profile_cards = []
        self.room_cards = []
        self.is_system_on = False
        self.current_room = None
        self.room_devices = {}

        # =========================
        # Topbar
        # =========================

        self.topbar = TopBar(self)

        # =========================
        # Timer
        # =========================

        self.timer_manager = TimerManager()

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)

        # =========================
        # Pages
        # =========================

        self.home_page = HomePage()

        self.calibration_page = CalibrationPage(
            self.open_create_profile_page,
            self.go_home
        )

        self.scenes_page = ScenesPage(
            self.open_create_room_page,
            self.go_home,
            self.open_room
        )

        self.devices_page = DevicesPage(
            self.open_create_device_page,
            lambda: self.pages.setCurrentWidget(
                self.scenes_page
            )
        )

        self.settings_page = SettingsPage(
            self.change_theme
        )

        self.create_room_page = CreateRoomPage(
            self.save_room,

            lambda: self.pages.setCurrentWidget(
                self.scenes_page
            )
        )
        self.room_devices_page = RoomDevicesPage(
            self.open_create_device_page,
            lambda: self.pages.setCurrentWidget(
                self.scenes_page
            )
        )

        self.create_device_page = CreateDevicePage(
            self.save_device,
            lambda: self.pages.setCurrentWidget(
                self.room_devices_page
            )
        )

        self.create_profile_page = CreateProfilePage(
            self.save_profile,

            # back callback
            lambda: self.pages.setCurrentWidget(self.calibration_page),

            # calibration callback (ПЕРЕХОД НА КАЛИБРОВКУ)
            lambda: self.pages.setCurrentWidget(self.calibration_page)
        )

        self.devices_data = (
            DeviceManager.load_devices()
        )

        self.load_profiles()
        self.load_rooms()
        # =========================
        # Главная кнопка
        # =========================

        self.home_page.power_button.clicked.connect(
            self.handle_button
        )

        # =========================
        # Stack Pages
        # =========================

        self.pages = QStackedLayout()

        self.pages.addWidget(self.home_page)
        self.pages.addWidget(self.calibration_page)
        self.pages.addWidget(self.scenes_page)
        self.pages.addWidget(self.devices_page)
        self.pages.addWidget(self.settings_page)
        self.pages.addWidget(self.create_profile_page)
        self.pages.addWidget(self.create_room_page)
        self.pages.addWidget(self.room_devices_page)

        self.pages.addWidget(self.create_device_page)

        # =========================
        # Menu Button
        # =========================

        self.menu_button = MenuButton()
        self.menu_button.clicked.connect(self.toggle_menu)

        # =========================
        # Back Button
        # =========================

        self.back_button = QPushButton("←")

        self.back_button.setFixedSize(50, 50)
        self.back_button.hide()
        self.back_button.setCursor(Qt.PointingHandCursor)

        self.back_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {SETTINGS_BG};
                border: none;
                border-radius: 25px;
                color: white;
                font-size: 20px;
            }}

            QPushButton:hover {{
                background-color: {SETTINGS_HOVER};
            }}
        """)

        self.back_button.clicked.connect(self.go_home)

        # =========================
        # Popup Menu
        # =========================

        self.menu_popup = MenuPopup()
        self.menu_popup.hide()
        self.menu_popup.home_btn.clicked.connect(
            self.go_home
        )

        self.menu_popup.calibration_btn.clicked.connect(
            lambda: self.open_widget(
                self.calibration_page
            )
        )

        self.menu_popup.scenes_btn.clicked.connect(
            lambda: self.open_widget(
                self.scenes_page
            )
        )

        self.menu_popup.settings_btn.clicked.connect(
            lambda: self.open_widget(
                self.settings_page
            )
        )


        # =========================
        # Layout
        # =========================

        content_top_layout = QHBoxLayout()
        content_top_layout.setContentsMargins(20, 20, 20, 0)

        content_top_layout.addWidget(self.back_button)
        content_top_layout.addStretch()
        content_top_layout.addWidget(self.menu_button)

        pages_widget = QWidget()
        pages_widget.setLayout(self.pages)

        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        content_layout.addWidget(pages_widget)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        main_layout.addWidget(self.topbar)
        main_layout.addLayout(content_top_layout)
        main_layout.addLayout(content_layout)

        self.setLayout(main_layout)

        # popup position
        self.menu_popup.setParent(self)
        self.menu_popup.move(
            self.width() - self.menu_popup.width(),
            110
        )
        self.is_system_on = False
        self.sync_power_ui()
        self.home_page.set_timer_visible(False)

    # =========================
    # PROFILE SELECT
    # =========================

    def select_profile(self, profile_name):

        # =========================
        # BLOCK IF SYSTEM ON
        # =========================

        if self.is_system_on:

            msg = QMessageBox(self)
            msg.setWindowTitle("Внимание")
            msg.setText(
                "Нельзя сменить профиль пока умный дом включён.\n\n"
                "Выключить систему?"
            )

            msg.setStandardButtons(
                QMessageBox.Yes | QMessageBox.No
            )

            result = msg.exec()

            if result == QMessageBox.Yes:

                # выключаем систему
                self.home_page.power_button.setChecked(False)
                self.home_page.power_button.is_on = False
                self.home_page.power_button.toggle_state()

                self.is_system_on = False
                self.timer.stop()
                self.sync_power_ui()

            else:
                return  # отмена смены профиля

        # =========================
        # APPLY PROFILE
        # =========================

        self.active_profile = profile_name
        self.topbar.set_profile_name(profile_name)

        for card in self.profile_cards:

            if card.profile_name == profile_name:
                card.set_selected(True)
            else:
                card.set_selected(False)

    # =========================
    # SAVE PROFILE
    # =========================

    def save_profile(self, profile_name):

        profile_card = ProfileCard(
            profile_name,
            self.delete_profile,
            self.select_profile,
            is_selected=False
        )

        self.profile_cards.append(profile_card)
        self.save_profiles_to_file()

        self.calibration_page.add_profile_widget(profile_card)

        self.pages.setCurrentWidget(self.calibration_page)

    # =========================
    # DELETE PROFILE
    # =========================

    def delete_profile(self, profile_widget):

        if profile_widget in self.profile_cards:
            self.profile_cards.remove(profile_widget)

        if self.active_profile == profile_widget.profile_name:
            self.active_profile = None
            self.topbar.set_profile_name("No profile")

        profile_widget.deleteLater()
        self.save_profiles_to_file()

    # =========================
    # WARNING IF NO PROFILE
    # =========================

    def show_no_profile_warning(self):

        msg = QMessageBox(self)
        msg.setWindowTitle("Нет профиля")
        msg.setText("Для включения нужно выбрать профиль")

        btn_create = msg.addButton(
            "Создать / выбрать",
            QMessageBox.AcceptRole
        )

        btn_later = msg.addButton(
            "Позже",
            QMessageBox.RejectRole
        )

        msg.exec()

        if msg.clickedButton() == btn_create:
            self.pages.setCurrentWidget(self.calibration_page)

    def sync_power_ui(self):

        self.home_page.power_button.is_on = self.is_system_on
        self.home_page.power_button.update_style()

        if self.is_system_on:

            self.home_page.power_button.setText("ВЫКЛ")
            self.home_page.timer_label.show()

        else:

            self.home_page.power_button.setText("ВКЛ")
            self.home_page.timer_label.hide()
            self.home_page.timer_label.setText("00:00:00")

    # =========================
    # HANDLE POWER BUTTON
    # =========================

    def handle_button(self):

        # NO PROFILE CHECK (оставь как есть у тебя выше)
        if not self.active_profile:

            msg = QMessageBox(self)
            msg.setWindowTitle("Нет профиля")
            msg.setText("Нельзя включить систему без выбранного профиля")

            btn_select = msg.addButton("Выбрать профиль", QMessageBox.AcceptRole)
            btn_later = msg.addButton("Позже", QMessageBox.RejectRole)

            msg.exec()

            if msg.clickedButton() == btn_select:
                self.pages.setCurrentWidget(self.calibration_page)

            return

        # TOGGLE SYSTEM
        self.is_system_on = not self.is_system_on

        if self.is_system_on:

            self.timer_manager.reset()
            self.timer.start(1000)

        else:

            self.timer.stop()

        #  ВСЕГДА СИНХРОНИЗАЦИЯ UI
        self.sync_power_ui()

    # =========================
    # TIMER
    # =========================

    def update_timer(self):

        if not self.is_system_on:
            return

        self.timer_manager.update()

        self.home_page.timer_label.setText(
            self.timer_manager.get_time()
        )

    # =========================
    # NAVIGATION
    # =========================

    def toggle_menu(self):

        self.menu_popup.setVisible(
            not self.menu_popup.isVisible()
        )

    def open_page(self, index):
        self.pages.setCurrentIndex(index)
        self.back_button.show()
        self.menu_popup.hide()

    # =========================
    # OPEN WIDGET
    # =========================

    def open_widget(self, widget):

        self.pages.setCurrentWidget(widget)

        if widget == self.home_page:
            self.back_button.hide()

        else:
            self.back_button.show()

        self.menu_popup.hide()


    def go_home(self):

        self.pages.setCurrentIndex(0)
        self.back_button.hide()
        self.menu_popup.hide()
        self.home_page.power_button.is_on = self.is_system_on

    def go_back(self):

        current = self.pages.currentWidget()

        # если мы на странице создания профиля
        if current == self.create_profile_page:
            self.pages.setCurrentWidget(self.calibration_page)
            return

        # если мы на страницах внутри калибровок
        if current == self.calibration_page:
            self.pages.setCurrentWidget(self.home_page)
            self.back_button.hide()
            return

        # fallback
        self.pages.setCurrentWidget(self.home_page)
        self.back_button.hide()

    def open_create_profile_page(self):
        self.create_profile_page.reset()

        self.pages.setCurrentWidget(self.create_profile_page)
        self.back_button.hide()

    def toggle_maximize(self):

        if self.isMaximized():
            self.showNormal()
        else:
            self.showMaximized()

    # =========================
    # DRAG WINDOW
    # =========================

    def mousePressEvent(self, event):

        if event.button() == Qt.LeftButton:
            self.old_position = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):

        if event.buttons() == Qt.LeftButton:

            delta = QPoint(
                event.globalPosition().toPoint()
                - self.old_position
            )

            self.move(
                self.x() + delta.x(),
                self.y() + delta.y()
            )

            self.old_position = event.globalPosition().toPoint()

    # =========================
    # RESIZE POPUP
    # =========================

    def resizeEvent(self, event):

        super().resizeEvent(event)

        self.menu_popup.move(
            self.width() - self.menu_popup.width(),
            110
        )

    def load_profiles(self):

        profiles = ProfileManager.load_profiles()

        for profile_name in profiles:
            profile_card = ProfileCard(
                profile_name,
                self.delete_profile,
                self.select_profile,
                is_selected=False
            )

            self.profile_cards.append(profile_card)

            self.calibration_page.add_profile_widget(
                profile_card
            )

    def save_profiles_to_file(self):

        profiles = []

        for card in self.profile_cards:
            profiles.append(card.profile_name)

        ProfileManager.save_profiles(profiles)

    def open_create_room_page(self):

        self.create_room_page.reset()

        self.pages.setCurrentWidget(
            self.create_room_page
        )

        self.back_button.hide()

    def save_room(self, room_name):

        room_card = RoomCard(
            room_name,
            self.delete_room
        )

        self.room_cards.append(room_card)

        self.scenes_page.add_room_widget(
            room_card
        )

        self.save_rooms_to_file()

        self.pages.setCurrentWidget(
            self.scenes_page
        )

    # =========================
    # DELETE ROOM
    # =========================

    def delete_room(self, room_widget):

        if room_widget in self.room_cards:
            self.room_cards.remove(room_widget)

        room_widget.deleteLater()

        RoomManager.save_rooms(
            [
                card.room_name
                for card in self.room_cards
            ]
        )

    # =========================
    # SAVE ROOM
    # =========================

    def save_room(self, room_name):

        room_card = RoomCard(
            room_name,
            self.delete_room,
            self.open_room
        )

        self.room_cards.append(room_card)

        self.scenes_page.add_room_widget(
            room_card
        )

        RoomManager.save_rooms(
            [
                card.room_name
                for card in self.room_cards
            ]
        )

        self.pages.setCurrentWidget(
            self.scenes_page
        )

    # =========================
    # LOAD ROOMS
    # =========================

    def load_rooms(self):

        rooms = RoomManager.load_rooms()

        for room_name in rooms:
            room_card = RoomCard(
                room_name,
                self.delete_room,
                self.open_room
            )

            self.room_cards.append(room_card)

            self.scenes_page.add_room_widget(
                room_card
            )

    # =========================
    # OPEN ROOM
    # =========================

    def open_room(self, room_name):

        self.current_room = room_name

        self.devices_page.clear_devices()

        room_devices = self.devices_data.get(
            room_name,
            []
        )

        for device in room_devices:
            device_card = DeviceCard(
                device["name"],
                device["icon"],
                self.delete_device
            )

            self.devices_page.add_device_widget(
                device_card
            )

        self.devices_page.title.setText(
            f"📱 {room_name}"
        )

        self.pages.setCurrentWidget(
            self.devices_page
        )

    def open_create_device_page(self):

        self.create_device_page.reset()

        self.pages.setCurrentWidget(
            self.create_device_page
        )

    def save_device(
            self,
            device_name,
            icon
    ):

        device = {
            "name": device_name,
            "icon": icon
        }

        if self.current_room not in self.devices_data:
            self.devices_data[
                self.current_room
            ] = []

        self.devices_data[
            self.current_room
        ].append(device)

        DeviceManager.save_devices(
            self.devices_data
        )

        device_card = DeviceCard(
            device_name,
            icon,
            self.delete_device
        )

        self.devices_page.add_device_widget(
            device_card
        )

        self.pages.setCurrentWidget(
            self.devices_page
        )

    def delete_device(self, device_widget):

        room_devices = self.devices_data.get(
            self.current_room,
            []
        )

        self.devices_data[
            self.current_room
        ] = [

            device for device in room_devices

            if not (
                    device["name"]
                    == device_widget.device_name
            )
        ]

        DeviceManager.save_devices(
            self.devices_data
        )

        device_widget.deleteLater()

    def clear_devices(self):

        while self.devices_layout.count():

            item = self.devices_layout.takeAt(0)

            widget = item.widget()

            if widget:
                widget.deleteLater()

    # =========================
    # OPEN CREATE DEVICE PAGE
    # =========================

    def open_create_device_page(self):

        self.create_device_page.reset()

        self.pages.setCurrentWidget(
            self.create_device_page
        )

    # =========================
    # CHANGE THEME
    # =========================

    def change_theme(
        self,
        main_color,
        hover_color
    ):

        # POWER BUTTON

        self.home_page.power_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {main_color};
                border: none;
                border-radius: 90px;
                color: white;
                font-weight: bold;
            }}

            QPushButton:hover {{
                background-color: {hover_color};
            }}
        """)

        # MENU BUTTON

        self.menu_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {main_color};
                border: none;
                border-radius: 25px;
                color: white;
                font-size: 18px;
            }}

            QPushButton:hover {{
                background-color: {hover_color};
            }}
        """)

        # BACK BUTTON

        self.back_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {main_color};
                border: none;
                border-radius: 25px;
                color: white;
                font-size: 20px;
            }}

            QPushButton:hover {{
                background-color: {hover_color};
            }}
        """)

