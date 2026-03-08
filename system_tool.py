import subprocess
import webbrowser
import os
import pyautogui
from datetime import datetime

APP_MAP = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "paint": "mspaint.exe",
    "chrome": "chrome",
    "google chrome": "chrome",
    "firefox": "firefox",
    "vs code": "code",
    "vscode": "code",
    "file explorer": "explorer",
    "explorer": "explorer",
    "task manager": "taskmgr",
    "cmd": "cmd",
    "command prompt": "cmd",
    "word": "winword",
    "excel": "excel",
    "powerpoint": "powerpnt",
    "spotify": "spotify",
    "discord": "discord",
    "whatsapp": "whatsapp",
}

def open_app(app_name: str) -> str:
    """Open an application by name."""
    name = app_name.lower().strip()
    exe = APP_MAP.get(name)

    if exe:
        try:
            subprocess.Popen(exe, shell=True)
            return f"✅ Opened {app_name.title()}"
        except Exception as e:
            return f"❌ Could not open {app_name}: {str(e)}"

    # Try direct open
    try:
        subprocess.Popen(name, shell=True)
        return f"✅ Trying to open: {app_name}"
    except Exception:
        return f"❌ App not found: {app_name}. Try saying the exact app name."

def take_screenshot() -> str:
    """Take a screenshot and save it."""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        return f"📸 Screenshot saved as {filename}"
    except Exception as e:
        return f"❌ Screenshot failed: {str(e)}"

def get_system_info() -> str:
    """Get basic system information."""
    import platform
    info = platform.uname()
    return f"System: {info.system} {info.release}, Machine: {info.machine}"
