from pathlib import Path

from managers import wallpaper

STATE_FILE = Path.home() / ".local" / "state" / "void-themes" / "current"


def _readState():
    if not STATE_FILE.is_file():
        return []
    return STATE_FILE.read_text().splitlines()


def setTheme(currTheme):
    wallpaper.setWallpaper(currTheme)
    saveTheme(currTheme)


def saveTheme(currTheme):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    wallpaperDir = Path(currTheme["wallpaper_dir"]).expanduser()
    STATE_FILE.write_text(f"{currTheme['name']}\n{wallpaperDir}\n")


def getCurrentTheme():
    state = _readState()
    return state[0].strip() or None if state else None


def getCurrentWallpaperDir():
    state = _readState()
    return state[1].strip() or None if len(state) > 1 else None
