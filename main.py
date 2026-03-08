"""
 ██╗ █████╗ ██████╗ ██╗   ██╗██╗███████╗    ██████╗      ██████╗
 ██║██╔══██╗██╔══██╗██║   ██║██║██╔════╝    ╚════██╗    ██╔═████╗
 ██║███████║██████╔╝██║   ██║██║███████╗     █████╔╝    ██║██╔██║
██ ██║██╔══██║██╔══██╗╚██╗ ██╔╝██║╚════██║    ██╔═══╝     ████╔╝██║
╚█████╔╝██║  ██║██║  ██║ ╚████╔╝ ██║███████║    ███████╗    ╚██████╔╝
 ╚════╝ ╚═╝  ╚═╝╚═╝  ╚═╝  ╚═══╝  ╚═╝╚══════╝    ╚══════╝     ╚═════╝
                        Advanced AI Personal Assistant
"""

import sys
import os

# Make sure imports work from root directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    print("⚡ Starting Jarvis 2.0...")
    print("📦 Loading modules...")

    try:
        from ui.app import run
        print("All systems ready!")
        print("Launching UI...\n")
        run()
    except ImportError as e:
        print(f" Import error: {e}")
        print(" Make sure you installed all requirements:")
        print("   pip install -r requirements.txt")
    except Exception as e:
        print(f" Startup error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
