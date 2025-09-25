import base64
import re
import ttkbootstrap as tb
from tkinter import messagebox


def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()


def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)


def validate_master_key(master_key):
    if len(master_key) < 8:
        return "Master Key must be at least 8 characters."
    if not re.search(r"[A-Z]", master_key):
        return "Master Key must contain at least one uppercase letter."
    return None


def save_and_encrypt_notes():
    title = title_entry.get()
    message = input_text.get("1.0", tb.END).strip()
    master_secret = master_secret_input.get()

    error_message = validate_master_key(master_secret)
    if error_message:
        key_info_label.config(text=error_message, bootstyle="danger")
        return
    else:
        key_info_label.config(text="")  # clear error

    if len(title) == 0 or len(message) == 0:
        messagebox.showinfo(title="Error!", message="Please provide all information.")
    else:
        message_encrypted = encode(master_secret, message)
        try:
            with open("mysecret.txt", "a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:
            with open("mysecret.txt", "w") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        finally:
            title_entry.delete(0, tb.END)
            master_secret_input.delete(0, tb.END)
            input_text.delete("1.0", tb.END)


def decrypted_notes():
    message_encrypted = input_text.get("1.0", tb.END).strip()
    master_secret = master_secret_input.get()

    error_message = validate_master_key(master_secret)
    if error_message:
        key_info_label.config(text=error_message, bootstyle="danger")
        return
    else:
        key_info_label.config(text="")  # clear error

    if len(message_encrypted) == 0:
        messagebox.showinfo(title="Error", message="Please enter encrypted text.")
    else:
        try:
            decrypted_message = decode(master_secret, message_encrypted)
            input_text.delete("1.0", tb.END)
            input_text.insert("1.0", decrypted_message)
        except:
            messagebox.showinfo(title="Error", message="Invalid encrypted text or wrong key.")


# UI
app = tb.Window(themename="cyborg")
app.title("Secret Notes")
app.geometry("700x800")

# Title
title_label = tb.Label(app, text="Enter Your Title", font=("Verdana", 16))
title_label.pack(pady=10)

title_entry = tb.Entry(app, width=40, bootstyle="info")
title_entry.pack(pady=5)

# Secret Notes
input_info_label = tb.Label(app, text="Enter Your Secret Notes", font=("Verdana", 16))
input_info_label.pack(pady=10)

input_text = tb.Text(app, width=60, height=20)
input_text.pack(pady=5)

# Master Key
master_secret_label = tb.Label(app, text="Enter Your Master Key", font=("Verdana", 16))
master_secret_label.pack(pady=10)

master_secret_input = tb.Entry(app, width=40, bootstyle="warning", show="*")
master_secret_input.pack(pady=5)

# Key Info (validation message here!)
key_info_label = tb.Label(app, text="", font=("Verdana", 10))
key_info_label.pack(pady=5)

# Buttons
save_button = tb.Button(app, text="Save & Encrypt", bootstyle="success", command=save_and_encrypt_notes)
save_button.pack(pady=10)

decrypt_button = tb.Button(app, text="Decrypt", bootstyle="danger", command=decrypted_notes)
decrypt_button.pack(pady=10)

app.mainloop()
