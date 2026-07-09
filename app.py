import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip
from gtts import gTTS
import pygame
import os
import tempfile


# ---------------------- FUNCTIONS ----------------------

def translate_text():
    text = input_text.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter some text.")
        return

    source = source_lang.get()
    target = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=source,
            target=target
        ).translate(text)

        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state="disabled")

    except Exception as e:
        messagebox.showerror("Translation Error", str(e))


def copy_text():
    text = output_text.get("1.0", tk.END).strip()

    if text:
        pyperclip.copy(text)
        messagebox.showinfo("Success", "Copied to clipboard!")


def speak_text():
    text = output_text.get("1.0", tk.END).strip()

    if not text:
        return

    try:
        tts = gTTS(text=text, lang=target_lang.get())

        temp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        filename = temp.name
        temp.close()

        tts.save(filename)

        pygame.mixer.init()
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

    except Exception:
        messagebox.showerror(
            "Error",
            "Text-to-Speech is unavailable for this language."
        )


# ---------------------- WINDOW ----------------------

root = tk.Tk()
root.title("Language Translation Tool")
root.geometry("750x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Language Translation Tool",
    font=("Arial", 20, "bold")
)

title.pack(pady=10)

# ---------------------- INPUT ----------------------

tk.Label(
    root,
    text="Enter Text",
    font=("Arial", 12, "bold")
).pack()

input_text = tk.Text(
    root,
    width=80,
    height=8,
    font=("Arial", 11)
)

input_text.pack(pady=5)

# ---------------------- LANGUAGES ----------------------

frame = tk.Frame(root)
frame.pack(pady=10)

languages = [
    "auto",
    "english",
    "hindi",
    "french",
    "spanish",
    "german",
    "italian",
    "japanese",
    "korean",
    "chinese",
    "arabic",
    "russian",
    "urdu",
    "portuguese"
]

tk.Label(frame, text="Source Language").grid(row=0, column=0)

source_lang = ttk.Combobox(
    frame,
    values=languages,
    width=20
)

source_lang.current(0)
source_lang.grid(row=1, column=0, padx=20)

tk.Label(frame, text="Target Language").grid(row=0, column=1)

target_lang = ttk.Combobox(
    frame,
    values=languages,
    width=20
)

target_lang.current(1)
target_lang.grid(row=1, column=1, padx=20)

# ---------------------- BUTTON ----------------------

translate_btn = tk.Button(
    root,
    text="Translate",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=20,
    command=translate_text
)

translate_btn.pack(pady=15)

# ---------------------- OUTPUT ----------------------

tk.Label(
    root,
    text="Translated Text",
    font=("Arial", 12, "bold")
).pack()

output_text = tk.Text(
    root,
    width=80,
    height=8,
    font=("Arial", 11),
    state="disabled"
)

output_text.pack()

# ---------------------- EXTRA BUTTONS ----------------------

button_frame = tk.Frame(root)
button_frame.pack(pady=15)

copy_btn = tk.Button(
    button_frame,
    text="Copy",
    width=15,
    command=copy_text
)

copy_btn.grid(row=0, column=0, padx=10)

speak_btn = tk.Button(
    button_frame,
    text="Speak",
    width=15,
    command=speak_text
)

speak_btn.grid(row=0, column=1, padx=10)

# ---------------------- START ----------------------

root.mainloop()