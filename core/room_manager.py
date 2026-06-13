import json
import os


ROOM_FILE = "data/rooms.json"


class RoomManager:

    @staticmethod
    def load_rooms():

        if not os.path.exists(ROOM_FILE):
            return []

        try:
            with open(
                ROOM_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read().strip()

                if not content:
                    return []

                return json.loads(content)

        except Exception:
            return []

    @staticmethod
    def save_rooms(rooms):

        with open(
            ROOM_FILE,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                rooms,
                file,
                ensure_ascii=False,
                indent=4
            )