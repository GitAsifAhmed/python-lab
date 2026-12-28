import os
import threading
import datetime
from tkinter import Tk, Label, LabelFrame, Text, Entry, Button, END, BooleanVar, Checkbutton
from PIL import Image, ImageTk

from speech_to_text import speech_to_text
from text_to_speech import text_to_speech
from action import handle_action

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "image", "jarvis.png")

BG_COLOR = "#1e1e1e"
CARD_COLOR = "#2c2c2c"
ACCENT_COLOR = "#00e5ff"
TEXT_COLOR = "#ffffff"


class AssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Desktop Assistant")
        self.root.geometry("540x700")
        self.root.resizable(False, False)
        self.root.config(bg=BG_COLOR)

        self.voice_enabled = BooleanVar(value=True)
        self.is_busy = False

        self.build_ui()

    def build_ui(self):
        # Header Frame
        frame = LabelFrame(
            self.root, padx=20, pady=10, borderwidth=2, relief="flat", bg=CARD_COLOR
        )
        frame.pack(pady=15, padx=25, fill="x")

        title_label = Label(
            frame, text="AI ASSISTANT", font=("Calibri", 20, "bold"),
            bg=CARD_COLOR, fg=ACCENT_COLOR
        )
        title_label.pack(pady=(5, 10))

        # Load assistant image safely
        if os.path.exists(IMAGE_PATH):
            img = Image.open(IMAGE_PATH).resize((180, 180))
            self.photo = ImageTk.PhotoImage(img)
            image_label = Label(frame, image=self.photo, bg=CARD_COLOR)
            image_label.pack(pady=5)

        self.status_label = Label(
            frame, text="Status: Ready", font=("Calibri", 11),
            bg=CARD_COLOR, fg="#aaaaaa"
        )
        self.status_label.pack(pady=(5, 5))

        # Chat History Box
        self.chat_box = Text(
            self.root, font=("Calibri", 12), bg=CARD_COLOR, fg=TEXT_COLOR,
            wrap="word", state="disabled", height=11, padx=10, pady=8, relief="flat"
        )
        self.chat_box.pack(padx=25, pady=8, fill="x")

        # Input Entry Box
        self.entry = Entry(
            self.root, font=("Calibri", 13), bg="#333333", fg=TEXT_COLOR,
            insertbackground=TEXT_COLOR, relief="flat"
        )
        self.entry.pack(padx=25, pady=8, ipady=6, fill="x")
        self.entry.bind("<Return>", lambda event: self.send_text())

        # Buttons Row
        btn_frame = LabelFrame(self.root, bg=BG_COLOR, borderwidth=0)
        btn_frame.pack(pady=10)

        self.ask_btn = Button(
            btn_frame, text="Ask (Voice)", font=("Calibri", 12, "bold"),
            bg="#0d47a1", fg="white", width=13, pady=6, relief="flat",
            command=self.start_voice_thread
        )
        self.ask_btn.grid(row=0, column=0, padx=6)

        self.send_btn = Button(
            btn_frame, text="Send", font=("Calibri", 12, "bold"),
            bg="#1b5e20", fg="white", width=11, pady=6, relief="flat",
            command=self.send_text
        )
        self.send_btn.grid(row=0, column=1, padx=6)

        self.clear_btn = Button(
            btn_frame, text="Clear", font=("Calibri", 12, "bold"),
            bg="#b71c1c", fg="white", width=11, pady=6, relief="flat",
            command=self.clear_chat
        )
        self.clear_btn.grid(row=0, column=2, padx=6)

        # Voice Mute Toggle
        mute_check = Checkbutton(
            self.root, text="Voice Output Enabled", variable=self.voice_enabled,
            bg=BG_COLOR, fg="#cccccc", selectcolor=CARD_COLOR,
            activebackground=BG_COLOR, activeforeground="white", font=("Calibri", 11)
        )
        mute_check.pack(pady=4)

    def log_message(self, sender, message):
        timestamp = datetime.datetime.now().strftime("%H:%M")
        self.chat_box.config(state="normal")
        self.chat_box.insert(END, f"[{timestamp}] {sender}: {message}\n")
        self.chat_box.see(END)
        self.chat_box.config(state="disabled")

    def set_status(self, text, color="#aaaaaa"):
        self.status_label.config(text=f"Status: {text}", fg=color)

    def process_command(self, user_input):
        self.root.after(0, self.log_message, "You", user_input)
        self.root.after(0, self.set_status, "Thinking...", "#ffbe0b")

        reply, should_exit = handle_action(user_input)
        self.root.after(0, self.log_message, "Bot", reply)

        if self.voice_enabled.get():
            self.root.after(0, self.set_status, "Speaking...", "#00e5ff")
            text_to_speech(reply)

        self.root.after(0, self.set_status, "Ready", "#aaaaaa")
        self.is_busy = False

        if should_exit:
            self.root.after(300, self.root.destroy)

    def start_voice_thread(self):
        if self.is_busy:
            return
        self.is_busy = True
        self.set_status("Listening...", "#00ff41")

        def worker():
            spoken = speech_to_text()
            if spoken == "REQUEST_ERROR":
                self.root.after(0, self.log_message, "Bot", "Speech service unavailable. Check internet.")
                self.root.after(0, self.set_status, "Ready", "#aaaaaa")
                self.is_busy = False
                return
            if not spoken:
                self.root.after(0, self.log_message, "Bot", "Didn't hear anything. Please try again.")
                self.root.after(0, self.set_status, "Ready", "#aaaaaa")
                self.is_busy = False
                return
            self.process_command(spoken)

        threading.Thread(target=worker, daemon=True).start()

    def send_text(self):
        if self.is_busy:
            return
        user_input = self.entry.get().strip()
        if not user_input:
            return
        self.entry.delete(0, END)
        self.is_busy = True

        threading.Thread(target=self.process_command, args=(user_input,), daemon=True).start()

    def clear_chat(self):
        self.chat_box.config(state="normal")
        self.chat_box.delete("1.0", END)
        self.chat_box.config(state="disabled")


if __name__ == "__main__":
    root = Tk()
    app = AssistantGUI(root)
    root.mainloop()