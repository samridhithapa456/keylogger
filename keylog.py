import tkinter as tk
from datetime import datetime

LOG_FILE = "keystrokes_log.txt"

typed_text = ""

def log_key(event):
    global typed_text

    if event.keysym == "BackSpace":
        typed_text = typed_text[:-1]

    elif event.keysym == "Return":
        typed_text += "\n"

    elif event.keysym == "space":
        typed_text += " "

    elif len(event.char) == 1:
        typed_text += event.char

    # Update text area
    text_area.delete("1.0", tk.END)
    text_area.insert(tk.END, typed_text)

    # Log with timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} -> {event.keysym}\n")

# GUI window
root = tk.Tk()
root.title("Keystroke Logger (Educational Project)")
root.geometry("600x400")

label = tk.Label(
    root,
    text="Type inside this window (Content will be displayed properly)",
    font=("Arial", 13)
)
label.pack(pady=10)

text_area = tk.Text(root, font=("Consolas", 12), height=15)
text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

info = tk.Label(
    root,
    text="Keystrokes logged with timestamp in keystrokes_log.txt",
    font=("Arial", 10),
    fg="gray"
)
info.pack(pady=5)

root.bind("<Key>", log_key)

root.mainloop()
