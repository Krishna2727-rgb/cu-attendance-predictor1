from PIL import Image , ImageTk
import tkinter as tk
from tkinter import messagebox

class CUAttendanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chandigarh University - Attendance Predictor")
        self.root.geometry("400x620")
        self.root.configure(bg="#f3f4f6")

        # Header
        self.header = tk.Label(root, text="Chandigarh Attendance Predictor", font=("Helvetica", 18, "bold"), fg="#e11d48", bg="#f3f4f6")
        self.header.pack(pady=20)

        # Input Fields
        self.create_label("Total Classes Held:")
        self.ent_held = self.create_entry()

        self.create_label("Classes You Attended:")
        self.ent_attended = self.create_entry()

        self.create_label("Future Classes You Plan to Attend:")
        self.ent_future = self.create_entry()

        # Calculate Button
        self.btn_calc = tk.Button(root, text="Predict My Attendance", command=self.calculate, 
                                  bg="#2563eb", fg="white", font=("Helvetica", 12, "bold"), padx=20, pady=10)
        self.btn_calc.pack(pady=30)

        # Result Display
        self.lbl_result = tk.Label(root, text="Result: --%", font=("Helvetica", 14), bg="#f3f4f6")
        self.lbl_result.pack()

    def create_label(self, text):
        lbl = tk.Label(self.root, text=text, font=("Helvetica", 10), bg="#f3f4f6")
        lbl.pack(anchor="w", padx=50)

    def create_entry(self):
        ent = tk.Entry(self.root, font=("Helvetica", 12), width=25)
        ent.pack(pady=5)
        return ent

    def calculate(self):
        try:
            held = int(self.ent_held.get())
            attended = int(self.ent_attended.get())
            future = int(self.ent_future.get())

            total_held = held + future
            total_attended = attended + future
            
            percentage = (total_attended / total_held) * 100
            
            status = "SAFE ✅" if percentage >= 75 else "SHORTAGE ❌"
            color = "green" if percentage >= 75 else "red"

            self.lbl_result.config(text=f"Predicted: {percentage:.2f}%\nStatus: {status}", fg=color)
            
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Classes held cannot be zero")

if __name__ == "__main__":
    root = tk.Tk()
    app = CUAttendanceApp(root)
    root.mainloop()