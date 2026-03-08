import webbrowser
from core.llm_brain import ask_gemini
from memory.vector_store import save_memory, recall_memory

def route_command(command: str) -> str:
    """Route user command to appropriate tool or LLM."""
    if not command or not command.strip():
        return "I didn't catch that. Could you repeat?"

    cmd = command.lower().strip()

    # ── Social / Web Apps ────────────────────────────
    if any(w in cmd for w in ["open instagram", "instagram"]) and "open" in cmd:
        webbrowser.open("https://www.instagram.com/shankar__.7/?hl=en")
        return "Opening your Instagram profile!"

    elif any(w in cmd for w in ["open linkedin", "linkedin"]) and "open" in cmd:
        webbrowser.open("https://www.linkedin.com/in/siva-shankar-gunti-62399329b/")
        return "Opening your LinkedIn profile!"

    elif any(w in cmd for w in ["open github", "github"]) and "open" in cmd:
        webbrowser.open("https://github.com/SivaShankargunti")
        return "Opening your GitHub profile!"

    elif any(w in cmd for w in ["open gmail", "gmail"]) and "open" in cmd:
        webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
        return "Opening Gmail!"

    elif any(w in cmd for w in ["open google", "google"]) and "open" in cmd:
        webbrowser.open("https://www.google.com")
        return "Opening Google!"

    elif any(w in cmd for w in ["open youtube", "youtube"]) and "open" in cmd and not any(w in cmd for w in ["play", "song", "music", "video"]):
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube!"

    elif any(w in cmd for w in ["open mail", "open outlook", "outlook"]) and "open" in cmd:
        webbrowser.open("https://outlook.live.com")
        return "Opening Outlook Mail!"

    # ── YouTube / Music ──────────────────────────────
    elif any(w in cmd for w in ["play", "song", "music", "video"]):
        from tools.youtube_tool import play_youtube
        query = cmd
        for w in ["play", "on youtube", "youtube", "song", "music", "video", "open"]:
            query = query.replace(w, "")
        query = query.strip()
        if query:
            result = play_youtube(query)
            save_memory(f"User played: {query}")
            return result
        return "What would you like me to play?"

    # ── Open App ─────────────────────────────────────
    elif any(w in cmd for w in ["open", "launch", "start app"]):
        from tools.system_tool import open_app
        app = cmd
        for w in ["open", "launch", "start app", "start"]:
            app = app.replace(w, "")
        return open_app(app.strip())

    # ── Web Search ───────────────────────────────────
    elif any(w in cmd for w in ["search", "look up", "find"]):
        from tools.web_search_tool import search_web
        query = cmd
        for w in ["search for", "search", "look up", "find"]:
            query = query.replace(w, "")
        return search_web(query.strip())

    # ── Weather ──────────────────────────────────────
    elif any(w in cmd for w in ["weather", "temperature", "forecast", "rain"]):
        from tools.weather_tool import get_weather
        return get_weather()

    # ── Memory ───────────────────────────────────────
    elif any(w in cmd for w in ["remember", "my favorite", "i like", "i love", "i prefer"]):
        save_memory(command)
        return f"Got it! I'll remember: {command}"

    elif any(w in cmd for w in ["what did i", "do you remember", "recall"]):
        memories = recall_memory(command)
        if memories:
            return "Here's what I remember: " + " | ".join(memories)
        return "I don't have any relevant memories yet."

    # ── System ───────────────────────────────────────
    elif "screenshot" in cmd:
        from tools.system_tool import take_screenshot
        return take_screenshot()

    elif any(w in cmd for w in ["time", "what time"]):
        from datetime import datetime
        now = datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}"

    elif any(w in cmd for w in ["date", "today"]):
        from datetime import datetime
        today = datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}"

    # ── Fallback to Gemini ────────────────────────────
    else:
        memories = recall_memory(command, n=2)
        context = f"[User context: {', '.join(memories)}] " if memories else ""
        return ask_gemini(f"{context}{command}")

