"""
=========================================
Warisha AI Assistant
Theme Configuration
Version 1.1
=========================================
"""

# =====================================================
# DARK THEME (Default)
# =====================================================

DARK_THEME = {

    "BACKGROUND": "#1F232A",          # Main background
    "SIDEBAR": "#2B3139",             # Sidebar
    "HEADER": "#242B33",              # Top bar
    "CHAT_BG": "#1F232A",

    "USER_BUBBLE": "#62E6C7",         # Sky Mint
    "BOT_BUBBLE": "#343C46",

    "BUTTON": "#62E6C7",

    "BUTTON_TEXT": "#FFFFFF",

    "TEXT": "#FFFFFF",

    "SECONDARY_TEXT": "#B7BEC8",

    "ENTRY_BG": "#2D333B",

    "ENTRY_TEXT": "#FFFFFF",

    "STATUS_BG": "#242B33",

    "STATUS_TEXT": "#FFFFFF",

    "MENU_BG": "#2B3139",

    "MENU_TEXT": "#FFFFFF",

    "SEARCH_BG": "#343C46",

    "SEARCH_TEXT": "#FFFFFF",

    "BORDER": "#404854"

}


# =====================================================
# LIGHT THEME
# =====================================================

LIGHT_THEME = {

    "BACKGROUND": "#F5F7F9",

    "SIDEBAR": "#FFFFFF",

    "HEADER": "#E9EEF2",

    "CHAT_BG": "#F5F7F9",

    "USER_BUBBLE": "#62E6C7",

    "BOT_BUBBLE": "#FFFFFF",

    "BUTTON": "#62E6C7",

    "BUTTON_TEXT": "#202020",

    "TEXT": "#202020",

    "SECONDARY_TEXT": "#666666",

    "ENTRY_BG": "#FFFFFF",

    "ENTRY_TEXT": "#202020",

    "STATUS_BG": "#E9EEF2",

    "STATUS_TEXT": "#202020",

    "MENU_BG": "#FFFFFF",

    "MENU_TEXT": "#202020",

    "SEARCH_BG": "#FFFFFF",

    "SEARCH_TEXT": "#202020",

    "BORDER": "#D0D5DA"

}


# =====================================================
# ACTIVE THEME
# =====================================================

_current_theme = DARK_THEME.copy()


# =====================================================
# APPLY THEME
# =====================================================

def use_dark_theme():

    global _current_theme

    _current_theme = DARK_THEME.copy()


def use_light_theme():

    global _current_theme

    _current_theme = LIGHT_THEME.copy()


# =====================================================
# GET COLORS
# =====================================================

def get(name):

    return _current_theme[name]


# =====================================================
# COMPATIBILITY VARIABLES
# =====================================================
# Existing GUI code can still use:
# theme.BACKGROUND
# theme.BUTTON
# etc.
# =====================================================

BACKGROUND = _current_theme["BACKGROUND"]

SIDEBAR = _current_theme["SIDEBAR"]

HEADER = _current_theme["HEADER"]

CHAT_BG = _current_theme["CHAT_BG"]

USER_BUBBLE = _current_theme["USER_BUBBLE"]

BOT_BUBBLE = _current_theme["BOT_BUBBLE"]

BUTTON = _current_theme["BUTTON"]

BUTTON_TEXT = _current_theme["BUTTON_TEXT"]

TEXT = _current_theme["TEXT"]

SECONDARY_TEXT = _current_theme["SECONDARY_TEXT"]

ENTRY_BG = _current_theme["ENTRY_BG"]

ENTRY_TEXT = _current_theme["ENTRY_TEXT"]

STATUS_BG = _current_theme["STATUS_BG"]

STATUS_TEXT = _current_theme["STATUS_TEXT"]

MENU_BG = _current_theme["MENU_BG"]

MENU_TEXT = _current_theme["MENU_TEXT"]

SEARCH_BG = _current_theme["SEARCH_BG"]

SEARCH_TEXT = _current_theme["SEARCH_TEXT"]

BORDER = _current_theme["BORDER"]


# =====================================================
# REFRESH VARIABLES
# =====================================================

def refresh():

    global BACKGROUND
    global SIDEBAR
    global HEADER
    global CHAT_BG
    global USER_BUBBLE
    global BOT_BUBBLE
    global BUTTON
    global BUTTON_TEXT
    global TEXT
    global SECONDARY_TEXT
    global ENTRY_BG
    global ENTRY_TEXT
    global STATUS_BG
    global STATUS_TEXT
    global MENU_BG
    global MENU_TEXT
    global SEARCH_BG
    global SEARCH_TEXT
    global BORDER

    BACKGROUND = _current_theme["BACKGROUND"]

    SIDEBAR = _current_theme["SIDEBAR"]

    HEADER = _current_theme["HEADER"]

    CHAT_BG = _current_theme["CHAT_BG"]

    USER_BUBBLE = _current_theme["USER_BUBBLE"]

    BOT_BUBBLE = _current_theme["BOT_BUBBLE"]

    BUTTON = _current_theme["BUTTON"]

    BUTTON_TEXT = _current_theme["BUTTON_TEXT"]

    TEXT = _current_theme["TEXT"]

    SECONDARY_TEXT = _current_theme["SECONDARY_TEXT"]

    ENTRY_BG = _current_theme["ENTRY_BG"]

    ENTRY_TEXT = _current_theme["ENTRY_TEXT"]

    STATUS_BG = _current_theme["STATUS_BG"]

    STATUS_TEXT = _current_theme["STATUS_TEXT"]

    MENU_BG = _current_theme["MENU_BG"]

    MENU_TEXT = _current_theme["MENU_TEXT"]

    SEARCH_BG = _current_theme["SEARCH_BG"]

    SEARCH_TEXT = _current_theme["SEARCH_TEXT"]

    BORDER = _current_theme["BORDER"]