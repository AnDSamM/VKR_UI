import json
import os


PROFILE_FILE = "data/profiles.json"


class ProfileManager:

    @staticmethod
    def load_profiles():

        if not os.path.exists(PROFILE_FILE):
            return []

        with open(PROFILE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def save_profiles(profiles):

        with open(PROFILE_FILE, "w", encoding="utf-8") as file:
            json.dump(
                profiles,
                file,
                ensure_ascii=False,
                indent=4
            )