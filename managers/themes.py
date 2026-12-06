import json
from pathlib import Path

from managers import currentState
from interfaces import rofi

THEMES_DIR = Path(__file__).resolve().parent.parent / "themes"

themes = {}
themeNames = []


def selectTheme():
    themes.clear()
    themeNames.clear()

    for theme in THEMES_DIR.glob('*.json'):
        with theme.open("r", encoding="utf-8") as t:
            data = json.load(t)
        themes[theme.stem] = data
        themeNames.append(data["name"])

    selectedTheme = rofi.themeOptions(themes=themeNames)
    if selectedTheme is None:
        return

    for data in themes.values():
        if data["name"] == selectedTheme:
            currentState.setTheme(currTheme=data)
            return
