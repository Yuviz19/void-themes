import subprocess
import time
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}


def _ensureDaemon():
    running = subprocess.run(
        ["pgrep", "-x", "awww-daemon"], capture_output=True
    )
    if running.returncode == 0:
        return

    subprocess.Popen(
        ["awww-daemon"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )

    for _ in range(20):
        if subprocess.run(["awww", "query"], capture_output=True).returncode == 0:
            return
        time.sleep(0.1)


def _pickWallpaper(theme):
    dirName = Path(theme["wallpaper_dir"]).expanduser()
    if not dirName.is_dir():
        return None

    first = theme.get("first")
    if first:
        return dirName / first

    images = sorted(
        p for p in dirName.iterdir() if p.suffix.lower() in IMAGE_EXTENSIONS
    )
    return images[0] if images else None


def setWallpaper(theme):
    wallpaper = _pickWallpaper(theme)
    if wallpaper is None or not wallpaper.is_file():
        print(f"No wallpaper found in {theme['wallpaper_dir']}")
        return

    _ensureDaemon()
    subprocess.run(
        ["awww", "img", str(wallpaper), "--transition-type", "fade"],
        check=False,
    )
    subprocess.run(
        ["matugen", "image", str(wallpaper), "--mode", "dark", "--type", "scheme-tonal-spot"],
        check=False,
    )
