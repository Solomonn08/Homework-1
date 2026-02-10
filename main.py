import tkinter as tk
from tkinter import messagebox, font
import json
import random
import os

# --- LOGIC FUNCTIONS ---
def save_current_list():
    all_appointments = listbox.get(0, tk.END)
    with open("appointments.txt", "w") as f:
        for appt in all_appointments:
            f.write(appt + "\n")

def add_appointment(event=None):
    name = entry_name.get()
    tooth = entry_tooth.get()
    date = entry_date.get()
    if name and tooth and date:
        new_appt = f"{name} | Tooth: {tooth} | Date: {date}"
        listbox.insert(tk.END, new_appt)
        entry_name.delete(0, tk.END)
        entry_tooth.delete(0, tk.END)
        entry_date.delete(0, tk.END)
        save_current_list()
    else:
        messagebox.showwarning("Input Error", "Fill in all fields!")

def delete_appointment(event=None):
    try:
        selected_index = listbox.curselection()[0]
        listbox.delete(selected_index)
        save_current_list()
    except IndexError:
        messagebox.showwarning("Selection Error", "Select an appointment!")

def update_health_score(points):
    try:
        with open("hygiene_data.json", "r") as f:
            data = json.load(f)
    except:
        data = {"score": 50}
    data["score"] = max(0, min(100, data["score"] + points))
    with open("hygiene_data.json", "w") as f:
        json.dump(data, f)
    render_score(data["score"])

def render_score(score):
    score_label.config(text=f"Health Score: {score}%")
    if score > 70: score_label.config(fg="#1B5E20")
    elif score > 40: score_label.config(fg="#E65100")
    else: score_label.config(fg="#B71C1C")

# --- UI SETUP ---
root = tk.Tk()
root.title("SOLO DentistCare Manager")
root.geometry("460x900")
root.configure(bg="#D1D9E6")

BLACK = "#000000"
MED_BLUE = "#0D47A1"

# --- 1. THE SOLO LOGO WITH TOOTH ---
logo_canvas = tk.Canvas(root, width=150, height=120, bg="#D1D9E6", highlightthickness=0)
logo_canvas.pack(pady=10)
# The Blue Circle
logo_canvas.create_oval(15, 5, 135, 115, fill=MED_BLUE, outline=BLACK, width=2)
# The Text and Emoji combined
logo_canvas.create_text(75, 60, text="SOLO 🦷", fill="white", font=("Helvetica", 22, "bold"))

tk.Label(root, text="DentistCare Manager", font=("Helvetica", 22, "bold"), bg="#D1D9E6", fg=MED_BLUE).pack()

# --- 2. APPOINTMENT SECTION ---
input_frame = tk.Frame(root, bg="white", padx=15, pady=15, highlightthickness=3, highlightbackground=BLACK)
input_frame.pack(padx=20, pady=10, fill="x")

tk.Label(input_frame, text="PATIENT NAME:", font=("Helvetica", 11, "bold"), bg="white", fg=BLACK).pack(anchor="w")
entry_name = tk.Entry(input_frame, bg="#EEEEEE", fg=BLACK, highlightthickness=1, highlightbackground=BLACK)
entry_name.pack(fill="x", pady=(2, 10))

tk.Label(input_frame, text="TOOTH NUMBER:", font=("Helvetica", 11, "bold"), bg="white", fg=BLACK).pack(anchor="w")
entry_tooth = tk.Entry(input_frame, bg="#EEEEEE", fg=BLACK, highlightthickness=1, highlightbackground=BLACK)
entry_tooth.pack(fill="x", pady=(2, 10))

tk.Label(input_frame, text="DATE (MM/DD):", font=("Helvetica", 11, "bold"), bg="white", fg=BLACK).pack(anchor="w")
entry_date = tk.Entry(input_frame, bg="#EEEEEE", fg=BLACK, highlightthickness=1, highlightbackground=BLACK)
entry_date.pack(fill="x", pady=(2, 10))

btn_add = tk.Label(root, text="ADD NEW APPOINTMENT", bg=MED_BLUE, fg="white", 
                  font=("Helvetica", 14, "bold"), pady=12, highlightthickness=2, highlightbackground=BLACK, cursor="hand2")
btn_add.pack(pady=10, padx=20, fill="x")
btn_add.bind("<Button-1>", add_appointment)

# --- 3. SCHEDULE LIST ---
listbox = tk.Listbox(root, font=("Courier", 13, "bold"), bg="white", fg=BLACK, height=6, highlightthickness=3, highlightbackground=BLACK)
listbox.pack(padx=20, pady=5, fill="x")

btn_delete = tk.Label(root, text="DELETE SELECTED", bg="#B71C1C", fg="white", 
                     font=("Helvetica", 14, "bold"), pady=10, highlightthickness=2, highlightbackground=BLACK, cursor="hand2")
btn_delete.pack(pady=5, padx=20, fill="x")
btn_delete.bind("<Button-1>", delete_appointment)

# --- 4. HYGIENE TRACKER SECTION ---
tk.Label(root, text="DAILY HYGIENE LOG", font=("Helvetica", 14, "bold"), bg="#D1D9E6", fg=MED_BLUE).pack(pady=10)

tracker_frame = tk.Frame(root, bg="white", padx=15, pady=15, highlightthickness=3, highlightbackground=BLACK)
tracker_frame.pack(padx=20, fill="x")

score_label = tk.Label(tracker_frame, text="Health Score: 50%", font=("Helvetica", 20, "bold"), bg="white", fg=BLACK)
score_label.pack()

btn_frame = tk.Frame(tracker_frame, bg="white")
btn_frame.pack(pady=10)

def create_mini_btn(parent, text, color, pts, col):
    btn = tk.Label(parent, text=text, bg=color, fg="white", font=("Helvetica", 10, "bold"), padx=10, pady=5, highlightthickness=1, highlightbackground=BLACK)
    btn.grid(row=0, column=col, padx=5)
    btn.bind("<Button-1>", lambda e: update_health_score(pts))
    return btn

create_mini_btn(btn_frame, "Brushed", "#4CAF50", 5, 0)
create_mini_btn(btn_frame, "Flossed", "#2196F3", 10, 1)
create_mini_btn(btn_frame, "Sugar", "#F44336", -15, 2)

# --- STARTUP LOADING ---
def load_data():
    if os.path.exists("appointments.txt"):
        with open("appointments.txt", "r") as f:
            for line in f:
                if line.strip():
                    listbox.insert(tk.END, line.strip())
    try:
        with open("hygiene_data.json", "r") as f:
            score_data = json.load(f)
            render_score(score_data["score"])
    except:
        render_score(50)

load_data()
root.mainloop()
