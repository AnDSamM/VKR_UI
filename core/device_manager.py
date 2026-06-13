import json
import os


class DeviceManager:

    FILE_PATH = "devices.json"

    @classmethod
    def load_devices(cls):

        if not os.path.exists(cls.FILE_PATH):
            return {}

        try:

            with open(
                cls.FILE_PATH,
                "r",
                encoding="utf-8"
            ) as file:

                data = file.read().strip()

                if not data:
                    return {}

                return json.loads(data)

        except:
            return {}

    @classmethod
    def save_devices(cls, data):

        with open(
            cls.FILE_PATH,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )