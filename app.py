import customtkinter as ctk
import threading
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ── Color Palette ────────────────────────────────────────────
BG_DEEP    = "#050508"
BG_PANEL   = "#0a0a12"
BG_CARD    = "#0e0e1a"
BG_INPUT   = "#13131f"
ACCENT     = "#00d4ff"
ACCENT2    = "#7b2fff"
GREEN      = "#00ff88"
ORANGE     = "#ff9500"
RED        = "#ff3b3b"
TEXT_PRI   = "#e8e8f0"
TEXT_SEC   = "#6b6b8a"
USER_BG    = "#0f1f3a"
BOT_BG     = "#120a2a"


class AnimatedDot(ctk.CTkLabel):
    """Animated 'thinking' dots indicator."""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, text="", **kwargs)
        self._running = False
        self._frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        self._idx = 0

    def start(self):
        self._running = True
        self._animate()

    def stop(self):
        self._running = False
        self.configure(text="")

    def _animate(self):
        if self._running:
            self.configure(text=self._frames[self._idx % len(self._frames)])
            self._idx += 1
            self.after(80, self._animate)


class ChatBubble(ctk.CTkFrame):
    def __init__(self, parent, sender: str, message: str, is_user: bool, timestamp: str, **kwargs):
        bg = USER_BG if is_user else BOT_BG
        super().__init__(parent, fg_color=bg, corner_radius=14, **kwargs)

        # Header row
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=14, pady=(10, 2))

        icon = "👤" if is_user else "⚡"
        name_color = ACCENT if not is_user else "#8888cc"

        ctk.CTkLabel(
            header, text=f"{icon}  {sender}",
            font=ctk.CTkFont(family="Courier New", size=11, weight="bold"),
            text_color=name_color
        ).pack(side="left")

        ctk.CTkLabel(
            header, text=timestamp,
            font=ctk.CTkFont(size=10),
            text_color=TEXT_SEC
        ).pack(side="right")

        # Message
        ctk.CTkLabel(
            self, text=message,
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=TEXT_PRI,
            wraplength=640,
            justify="left",
            anchor="w"
        ).pack(fill="x", padx=14, pady=(2, 10))


class JarvisApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("JARVIS 2.0  —  Advanced AI Assistant")
        self.geometry("980x700")
        self.minsize(800, 600)
        self.configure(fg_color=BG_DEEP)

        self._is_listening = False
        self._build_layout()
        self._show_welcome()

    # ── Layout ───────────────────────────────────────────────
    def _build_layout(self):
        # Top bar
        self._build_topbar()

        # Body: sidebar + chat
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=0, pady=0)
        body.columnconfigure(1, weight=1)
        body.rowconfigure(0, weight=1)

        self._build_sidebar(body)
        self._build_chat_area(body)

    def _build_topbar(self):
        bar = ctk.CTkFrame(self, fg_color=BG_PANEL, height=58, corner_radius=0)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        # Logo
        ctk.CTkLabel(
            bar,
            text="  ⚡ JARVIS 2.0",
            font=ctk.CTkFont(family="Courier New", size=20, weight="bold"),
            text_color=ACCENT
        ).pack(side="left", padx=20)

        # Right side
        right = ctk.CTkFrame(bar, fg_color="transparent")
        right.pack(side="right", padx=16)

        self._clock_label = ctk.CTkLabel(
            right, text="",
            font=ctk.CTkFont(family="Courier New", size=12),
            text_color=TEXT_SEC
        )
        self._clock_label.pack(side="right", padx=(10, 0))

        self._status_label = ctk.CTkLabel(
            right,
            text="● READY",
            font=ctk.CTkFont(family="Courier New", size=12, weight="bold"),
            text_color=GREEN
        )
        self._status_label.pack(side="right")

        self._update_clock()

    def _build_sidebar(self, parent):
        sidebar = ctk.CTkFrame(parent, fg_color=BG_PANEL, width=200, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.pack_propagate(False)

        ctk.CTkLabel(
            sidebar, text="QUICK ACTIONS",
            font=ctk.CTkFont(family="Courier New", size=10, weight="bold"),
            text_color=TEXT_SEC
        ).pack(pady=(20, 8), padx=16, anchor="w")

        quick_cmds = [
            ("🎵  Play Music",      "play lofi music"),
            ("🌤  Weather",         "what is the weather today"),
            ("🔍  Search Web",      "search latest AI news"),
            ("🕐  Current Time",    "what time is it"),
            ("📅  Today's Date",    "what is today's date"),
            ("🖥  Open Notepad",    "open notepad"),
            ("📸  Screenshot",      "take a screenshot"),
            ("🧹  Clear Chat",      "__clear__"),
        ]

        for label, cmd in quick_cmds:
            btn = ctk.CTkButton(
                sidebar,
                text=label,
                font=ctk.CTkFont(size=12),
                fg_color="transparent",
                hover_color=BG_CARD,
                text_color=TEXT_PRI,
                anchor="w",
                height=36,
                corner_radius=8,
                command=lambda c=cmd: self._quick_action(c)
            )
            btn.pack(fill="x", padx=10, pady=2)

        # Memory section
        ctk.CTkLabel(
            sidebar, text="MEMORY",
            font=ctk.CTkFont(family="Courier New", size=10, weight="bold"),
            text_color=TEXT_SEC
        ).pack(pady=(20, 8), padx=16, anchor="w")

        ctk.CTkButton(
            sidebar,
            text="🧠  View Memories",
            font=ctk.CTkFont(size=12),
            fg_color="transparent",
            hover_color=BG_CARD,
            text_color=TEXT_PRI,
            anchor="w",
            height=36,
            corner_radius=8,
            command=self._show_memories
        ).pack(fill="x", padx=10, pady=2)

        ctk.CTkButton(
            sidebar,
            text="🗑  Clear Memories",
            font=ctk.CTkFont(size=12),
            fg_color="transparent",
            hover_color="#2a0a0a",
            text_color="#ff6666",
            anchor="w",
            height=36,
            corner_radius=8,
            command=self._clear_memories
        ).pack(fill="x", padx=10, pady=2)

    def _build_chat_area(self, parent):
        chat_container = ctk.CTkFrame(parent, fg_color="transparent")
        chat_container.grid(row=0, column=1, sticky="nsew", padx=(1, 0))
        chat_container.rowconfigure(0, weight=1)
        chat_container.columnconfigure(0, weight=1)

        # Chat scroll
        self._chat_scroll = ctk.CTkScrollableFrame(
            chat_container,
            fg_color=BG_DEEP,
            corner_radius=0,
            scrollbar_button_color=BG_CARD,
            scrollbar_button_hover_color=ACCENT2
        )
        self._chat_scroll.grid(row=0, column=0, sticky="nsew")
        self._chat_scroll.columnconfigure(0, weight=1)

        # Thinking indicator
        self._thinking_frame = ctk.CTkFrame(chat_container, fg_color="transparent")
        self._thinking_frame.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 4))

        self._thinking_dot = AnimatedDot(
            self._thinking_frame,
            font=ctk.CTkFont(size=16),
            text_color=ACCENT
        )
        self._thinking_dot.pack(side="left")

        self._thinking_text = ctk.CTkLabel(
            self._thinking_frame, text="",
            font=ctk.CTkFont(size=12),
            text_color=TEXT_SEC
        )
        self._thinking_text.pack(side="left", padx=6)

        # Input area
        self._build_input_bar(chat_container)

    def _build_input_bar(self, parent):
        input_frame = ctk.CTkFrame(parent, fg_color=BG_PANEL, corner_radius=0, height=70)
        input_frame.grid(row=2, column=0, sticky="ew")
        input_frame.pack_propagate(False)

        inner = ctk.CTkFrame(input_frame, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=12, pady=12)

        self._input_box = ctk.CTkEntry(
            inner,
            placeholder_text="Ask Jarvis anything...",
            font=ctk.CTkFont(family="Segoe UI", size=14),
            fg_color=BG_INPUT,
            border_color=ACCENT2,
            border_width=1,
            text_color=TEXT_PRI,
            placeholder_text_color=TEXT_SEC,
            height=44,
            corner_radius=10
        )
        self._input_box.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self._input_box.bind("<Return>", self._on_send)
        self._input_box.bind("<FocusIn>", lambda e: self._input_box.configure(border_color=ACCENT))
        self._input_box.bind("<FocusOut>", lambda e: self._input_box.configure(border_color=ACCENT2))

        self._mic_btn = ctk.CTkButton(
            inner, text="🎤",
            width=44, height=44,
            fg_color=BG_INPUT,
            hover_color="#1a0a3a",
            border_color=ACCENT2,
            border_width=1,
            corner_radius=10,
            command=self._toggle_mic
        )
        self._mic_btn.pack(side="left", padx=(0, 8))

        self._send_btn = ctk.CTkButton(
            inner,
            text="Send  ➤",
            width=90, height=44,
            fg_color=ACCENT,
            hover_color="#00aacc",
            text_color="#000000",
            font=ctk.CTkFont(weight="bold", size=13),
            corner_radius=10,
            command=self._on_send
        )
        self._send_btn.pack(side="left")

    # ── Message Handling ─────────────────────────────────────
    def _add_bubble(self, sender: str, message: str, is_user: bool):
        ts = datetime.now().strftime("%I:%M %p")
        bubble = ChatBubble(
            self._chat_scroll,
            sender=sender,
            message=message,
            is_user=is_user,
            timestamp=ts
        )
        bubble.grid(
            row=self._chat_scroll.grid_size()[1],
            column=0,
            sticky="ew",
            padx=12,
            pady=(4, 4)
        )
        self._chat_scroll._parent_canvas.yview_moveto(1.0)

    def _show_welcome(self):
        self._add_bubble(
            "Jarvis",
            "Hello! I'm Jarvis 2.0 — your advanced AI assistant.\n\n"
            "I can help you:\n"
            "  • Play music on YouTube\n"
            "  • Search the web\n"
            "  • Open apps on your computer\n"
            "  • Answer any questions\n"
            "  • Remember your preferences\n\n"
            "Type a command below or click 🎤 to speak!",
            is_user=False
        )

    def _on_send(self, event=None):
        text = self._input_box.get().strip()
        if not text:
            return
        self._input_box.delete(0, "end")
        self._add_bubble("You", text, is_user=True)
        threading.Thread(target=self._process, args=(text,), daemon=True).start()

    def _process(self, command: str):
        self.after(0, self._show_thinking, True)
        try:
            from core.command_router import route_command
            response = route_command(command)
            from core.speech_output import speak_async
            speak_async(response)
        except Exception as e:
            response = f"Error: {str(e)}"
        self.after(0, self._show_thinking, False)
        self.after(0, self._add_bubble, "Jarvis", response, False)

    def _quick_action(self, cmd: str):
        if cmd == "__clear__":
            self._clear_chat()
            return
        self._input_box.delete(0, "end")
        self._input_box.insert(0, cmd)
        self._on_send()

    def _toggle_mic(self):
        if self._is_listening:
            return
        self._is_listening = True
        self._mic_btn.configure(fg_color=RED, text="⏹")
        threading.Thread(target=self._listen_thread, daemon=True).start()

    def _listen_thread(self):
        self.after(0, self.set_status, "LISTENING...", ORANGE)
        try:
            from core.speech_input import listen_once
            text = listen_once()
        except Exception as e:
            text = ""
        self._is_listening = False
        self.after(0, self._mic_btn.configure, {"fg_color": BG_INPUT, "text": "🎤"})
        if text:
            self.after(0, self._add_bubble, "You", text, True)
            threading.Thread(target=self._process, args=(text,), daemon=True).start()
        else:
            self.after(0, self.set_status, "READY", GREEN)

    def _show_thinking(self, active: bool):
        if active:
            self._thinking_dot.start()
            self._thinking_text.configure(text="Jarvis is thinking...")
            self.set_status("THINKING...", "#ffff44")
        else:
            self._thinking_dot.stop()
            self._thinking_text.configure(text="")
            self.set_status("READY", GREEN)

    # ── Utilities ────────────────────────────────────────────
    def set_status(self, text: str, color: str = GREEN):
        self._status_label.configure(text=f"● {text}", text_color=color)

    def _update_clock(self):
        now = datetime.now().strftime("%a %d %b  %I:%M:%S %p")
        self._clock_label.configure(text=now)
        self.after(1000, self._update_clock)

    def _clear_chat(self):
        for widget in self._chat_scroll.winfo_children():
            widget.destroy()
        self._add_bubble("Jarvis", "Chat cleared. How can I help you?", is_user=False)

    def _show_memories(self):
        from memory.vector_store import get_all_memories
        mems = get_all_memories()
        if not mems:
            self._add_bubble("Jarvis", "No memories stored yet. Tell me things like 'My favorite music is lofi' and I'll remember!", is_user=False)
        else:
            text = "🧠 Stored Memories:\n\n"
            for i, m in enumerate(mems[-10:], 1):
                text += f"{i}. {m['content']}\n"
            self._add_bubble("Jarvis", text, is_user=False)

    def _clear_memories(self):
        from memory.vector_store import clear_memories
        clear_memories()
        self._add_bubble("Jarvis", "🗑 All memories cleared.", is_user=False)


def run():
    app = JarvisApp()
    app.mainloop()


if __name__ == "__main__":
    run()
