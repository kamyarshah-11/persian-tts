import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import edge_tts
import asyncio
import os


class TTSApp:

    def __init__(self, root):
        self.root = root

        self.root.title("Kamyar Persian TTS")
        self.root.geometry("1000x880")
        self.root.resizable(False, False)
        self.root.configure(bg="#121212")

        self.colors = {
            "bg": "#121212",
            "frame": "#1e1e1e",
            "entry": "#252525",
            "text": "#ffffff",
            "secondary": "#aaaaaa",
            "button": "#3b82f6",
            "button_hover": "#2563eb",
        }

        self.voices = {
            "Farid - مرد": "fa-IR-FaridNeural",
            "Dilara - زن": "fa-IR-DilaraNeural",
        }

        self.audio_file = "temp_audio.mp3"

        self.create_gui()

    def create_gui(self):

        title = tk.Label(
            self.root,
            text="Persian Text To Speech",
            font=("Segoe UI", 24, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["text"],
        )

        title.pack(pady=(25, 5))

        subtitle = tk.Label(
            self.root,
            text="Convert Persian text into natural speech\nCreated by Kamyar",
            font=("Segoe UI", 10),
            bg=self.colors["bg"],
            fg=self.colors["secondary"],
        )

        subtitle.pack(pady=(0, 20))

        main_frame = tk.Frame(self.root, bg=self.colors["frame"])

        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        voice_frame = tk.Frame(main_frame, bg=self.colors["frame"])

        voice_frame.pack(fill=tk.X, padx=20, pady=(20, 10))

        tk.Label(
            voice_frame,
            text="Voice",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors["frame"],
            fg=self.colors["text"],
        ).pack(side=tk.LEFT)

        self.voice_box = ttk.Combobox(
            voice_frame,
            values=list(self.voices.keys()),
            state="readonly",
            width=25,
            font=("Segoe UI", 10),
        )

        self.voice_box.current(0)

        self.voice_box.pack(side=tk.RIGHT)
        text_buttons_frame = tk.Frame(main_frame, bg=self.colors["frame"])

        text_buttons_frame.pack(fill=tk.X, padx=20, pady=(10, 0))

        tk.Button(
            text_buttons_frame,
            text="🗑 پاک کردن",
            font=("Segoe UI", 10),
            bg="#333333",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2",
            command=self.clear_text,
        ).pack(side=tk.RIGHT, padx=5)

        tk.Button(
            text_buttons_frame,
            text="📋 کپی کردن",
            font=("Segoe UI", 10),
            bg="#333333",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2",
            command=self.copy_text,
        ).pack(side=tk.RIGHT, padx=5)

        self.text_box = tk.Text(
            main_frame,
            font=("Segoe UI", 13),
            bg=self.colors["entry"],
            fg=self.colors["text"],
            insertbackground="white",
            selectbackground="#3b82f6",
            width=100,
            height=20,
            relief=tk.FLAT,
            wrap=tk.WORD,
            padx=15,
            pady=15,
        )

        self.text_box.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.text_box.insert("1.0", "متن فارسی خود را اینجا وارد کنید...")

        button_frame = tk.Frame(main_frame, bg=self.colors["frame"])

        button_frame.pack(pady=20)

        tk.Button(
            button_frame,
            text="🔊  تبدیل به صدا",
            font=("Segoe UI", 11, "bold"),
            bg=self.colors["button"],
            fg="white",
            activebackground=self.colors["button_hover"],
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.generate_audio,
        ).pack(side=tk.LEFT, padx=8)

        tk.Button(
            button_frame,
            text="▶  پخش",
            font=("Segoe UI", 11),
            bg="#333333",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.play_audio,
        ).pack(side=tk.LEFT, padx=8)

        tk.Button(
            button_frame,
            text="💾  ذخیره",
            font=("Segoe UI", 11),
            bg="#333333",
            fg="white",
            activebackground="#444444",
            activeforeground="white",
            relief=tk.FLAT,
            bd=0,
            padx=25,
            pady=10,
            cursor="hand2",
            command=self.save_audio,
        ).pack(side=tk.LEFT, padx=8)

    def generate_audio(self):

        text = self.text_box.get("1.0", tk.END).strip()

        if not text:
            messagebox.showwarning("Warning", "لطفاً ابتدا متن را وارد کنید.")
            return

        voice = self.voices[self.voice_box.get()]

        try:

            asyncio.run(self.create_audio(text, voice))

            messagebox.showinfo("Success", "صدا با موفقیت ساخته شد.")

        except Exception as e:

            messagebox.showerror("Error", f"خطا در تبدیل متن:\n{e}")

    async def create_audio(self, text, voice):

        tts = edge_tts.Communicate(text, voice)

        await tts.save(self.audio_file)

    def play_audio(self):

        if not os.path.exists(self.audio_file):
            messagebox.showwarning("Warning", "ابتدا صدا را تولید کنید.")
            return

        os.startfile(os.path.abspath(self.audio_file))

    def save_audio(self):

        if not os.path.exists(self.audio_file):
            messagebox.showwarning("Warning", "ابتدا صدا را تولید کنید.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".mp3", filetypes=[("MP3 Audio", "*.mp3")]
        )

        if not file_path:
            return

        try:

            with open(self.audio_file, "rb") as source:

                with open(file_path, "wb") as destination:

                    destination.write(source.read())

            os.startfile(os.path.abspath(file_path))

        except Exception as e:

            messagebox.showerror("Error", f"خطا در ذخیره فایل:\n{e}")

    def clear_text(self):

        self.text_box.delete("1.0", tk.END)

    def copy_text(self):

        text = self.text_box.get("1.0", tk.END).strip()

        if not text:
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()


root = tk.Tk()

app = TTSApp(root)

root.mainloop()
