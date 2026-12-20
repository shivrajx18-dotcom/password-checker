import tkinter as tk
import hashlib
import secrets
import string

COMMON = {"password", "123456", "12345678", "qwerty", "admin", "letmein", "welcome", "iloveyou"}

def check_strength(pw):
    score, tips = 0, []
    if pw.lower() in COMMON:
        return 0, ["This is a very common password"]
    if len(pw) >= 12: score += 2
    elif len(pw) >= 8: score += 1
    else: tips.append("Use at least 8 characters, 12+ is better")
    if any(c.islower() for c in pw) and any(c.isupper() for c in pw): score += 1
    else: tips.append("Mix upper and lower case")
    if any(c.isdigit() for c in pw): score += 1
    else: tips.append("Add a number")
    if any(c in string.punctuation for c in pw): score += 1
    else: tips.append("Add a symbol")
    return score, tips

def on_check(event=None):
    pw = entry.get()
    score, tips = check_strength(pw)
    label = ["Very weak", "Weak", "Weak", "Medium", "Strong", "Very strong"][score]
    result.config(text=f"Strength: {label}\n" + "\n".join(tips))
    sha.config(text="SHA-256: " + hashlib.sha256(pw.encode()).hexdigest() if pw else "")

def on_generate():
    chars = string.ascii_letters + string.digits + string.punctuation
    pw = "".join(secrets.choice(chars) for _ in range(16))
    entry.delete(0, tk.END)
    entry.insert(0, pw)
    on_check()

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("520x300")
entry = tk.Entry(root, width=40, font=("Arial", 12))
entry.pack(pady=15)
entry.bind("<KeyRelease>", on_check)
tk.Button(root, text="Generate strong password", command=on_generate).pack()
result = tk.Label(root, text="", justify="left", font=("Arial", 11))
result.pack(pady=10)
sha = tk.Label(root, text="", wraplength=480, font=("Courier", 8))
sha.pack()
root.mainloop()