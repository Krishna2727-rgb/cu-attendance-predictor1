import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

class CUAttendanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chandigarh University - Attendance Predictor")
        self.root.geometry("450x620")
        self.root.configure(bg="#f3f4f6")

        # ── University Image ──────────────────────────────────────────
        image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cu_campus.jpg")
        try:
            img = Image.open(image_path)
            img = img.resize((450, 150), Image.LANCZOS)
            self.cu_photo = ImageTk.PhotoImage(img)
            self.lbl_image = tk.Label(root, image=self.cu_photo, bd=0)
            self.lbl_image.pack(fill="x")
        except FileNotFoundError:
            tk.Label(root, text="[Campus image not found — place cu_campus.jpg in same folder]",
                     bg="#d1d5db", fg="#6b7280",
                     font=("Helvetica", 9)).pack(fill="x", ipady=5)

        # ── Header ────────────────────────────────────────────────────
        self.header = tk.Label(root, text="CU Attendance Predictor",
                               font=("Helvetica", 18, "bold"),
                               fg="#e11d48", bg="#f3f4f6")
        self.header.pack(pady=14)

        # ── Input Fields ──────────────────────────────────────────────
        self.create_label("Total Classes Held:")
        self.ent_held = self.create_entry()

        self.create_label("Classes You Attended:")
        self.ent_attended = self.create_entry()

        self.create_label("Future Classes You Plan to Attend:")
        self.ent_future = self.create_entry()

        # ── Calculate Button ──────────────────────────────────────────
        self.btn_calc = tk.Button(root, text="Predict My Attendance",
                                  command=self.calculate,
                                  bg="#2563eb", fg="white",
                                  font=("Helvetica", 12, "bold"),
                                  padx=20, pady=10)
        self.btn_calc.pack(pady=24)

        # ── Result Display ────────────────────────────────────────────
        self.lbl_result = tk.Label(root, text="Result: --%",
                                   font=("Helvetica", 14), bg="#f3f4f6")
        self.lbl_result.pack()

    def create_label(self, text):
        lbl = tk.Label(self.root, text=text, font=("Helvetica", 10), bg="#f3f4f6")
        lbl.pack(anchor="w", padx=60)

    def create_entry(self):
        ent = tk.Entry(self.root, font=("Helvetica", 12), width=25)
        ent.pack(pady=5)
        return ent

    def calculate(self):
        try:
            held     = int(self.ent_held.get())
            attended = int(self.ent_attended.get())
            future   = int(self.ent_future.get())

            total_held     = held + future
            total_attended = attended + future
            percentage     = (total_attended / total_held) * 100

            status = "SAFE ✅"  if percentage >= 75 else "SHORTAGE ❌"
            color  = "green"    if percentage >= 75 else "red"

            self.lbl_result.config(
                text=f"Predicted: {percentage:.2f}%\nStatus: {status}",
                fg=color)

        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Classes held cannot be zero")

if __name__ == "__main__":
    root = tk.Tk()
    app  = CUAttendanceApp(root)
    root.mainloop()