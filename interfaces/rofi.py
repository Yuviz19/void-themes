import subprocess


def themeOptions(themes):
    result = subprocess.run(
        ["rofi", "-dmenu", "-i", "-p", "Select A Theme:"],
        input="\n".join(themes),
        capture_output=True,
        text=True,
        check=False,
    )

    selected = result.stdout.strip()
    if result.returncode != 0 or not selected:
        return None
    return selected
