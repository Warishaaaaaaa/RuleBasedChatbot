"""
=========================================
Warisha AI Assistant
Storage Manager
Version 1.1
=========================================
"""

import json
from pathlib import Path


# =====================================================
# Paths
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_FOLDER = BASE_DIR / "data"

CHAT_FILE = DATA_FOLDER / "chats.json"

SETTINGS_FILE = DATA_FOLDER / "settings.json"


# =====================================================
# Create Data Folder
# =====================================================

DATA_FOLDER.mkdir(exist_ok=True)


# =====================================================
# Default Settings
# =====================================================

DEFAULT_SETTINGS = {

    "theme": "dark",

    "font_size": 11,

    "bot_name": "Warisha AI"

}


# =====================================================
# Save Chats
# =====================================================

def save_chats(conversations):

    data = []

    for conversation in conversations:

        data.append({

            "title": conversation.title,

            "messages": conversation.messages

        })

    try:

        with open(

            CHAT_FILE,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                data,

                file,

                indent=4,

                ensure_ascii=False

            )

    except Exception as error:

        print("Error saving chats:", error)


# =====================================================
# Load Chats
# =====================================================

def load_chats():

    if not CHAT_FILE.exists():

        return []

    try:

        with open(

            CHAT_FILE,

            "r",

            encoding="utf-8"

        ) as file:

            return json.load(file)

    except Exception:

        return []


# =====================================================
# Save Settings
# =====================================================

def save_settings(settings):

    try:

        with open(

            SETTINGS_FILE,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                settings,

                file,

                indent=4,

                ensure_ascii=False

            )

    except Exception as error:

        print("Error saving settings:", error)


# =====================================================
# Load Settings
# =====================================================

def load_settings():

    if not SETTINGS_FILE.exists():

        save_settings(DEFAULT_SETTINGS)

        return DEFAULT_SETTINGS.copy()

    try:

        with open(

            SETTINGS_FILE,

            "r",

            encoding="utf-8"

        ) as file:

            return json.load(file)

    except Exception:

        return DEFAULT_SETTINGS.copy()


# =====================================================
# Reset Chats
# =====================================================

def reset_chats():

    save_chats([])


# =====================================================
# Reset Settings
# =====================================================

def reset_settings():

    save_settings(DEFAULT_SETTINGS)


# =====================================================
# Create Required Files
# =====================================================

def initialize():

    if not CHAT_FILE.exists():

        with open(

            CHAT_FILE,

            "w",

            encoding="utf-8"

        ) as file:

            json.dump(

                [],

                file,

                indent=4

            )

    if not SETTINGS_FILE.exists():

        save_settings(DEFAULT_SETTINGS)


# =====================================================
# Initialize Automatically
# =====================================================

initialize()
