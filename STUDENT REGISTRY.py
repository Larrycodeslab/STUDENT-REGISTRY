import os
import json
import tkinter as tk
from tkinter import ttk

DATA_FILE = "students.json"

class StudentRegistryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Registry")

        # Load existing data
        self.students = self.load_data()

        # Form frame
        form_frame = tk.Frame(root, padx=10, pady=10)
        form_frame.pack(fill="x")

        tk.Label(form_frame, text="Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="ID:").grid(row=1, column=0, sticky="w")
        self.id_entry = tk.Entry(form_frame)
        self.id_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Course:").grid(row=2, column=0, sticky="w")
        self.course_entry = tk.Entry(form_frame)
        self.course_entry.grid(row=2, column=1, padx=5, pady=5)

        add_button = tk.Button(form_frame, text="Add Student", command=self.add_student)
        add_button.grid(row=3, columnspan=2, pady=10)

        # Table frame
        table_frame = tk.Frame(root, padx=10, pady=10)
        table_frame.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(table_frame, columns=("Name", "ID", "Course"), show="headings")
        self.tree.heading("Name", text="Name")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Course", text="Course")
        self.tree.pack(fill="both", expand=True)

        # Populate table with existing students
        for student in self.students:
            self.tree.insert("", "end", values=(student["name"], student["id"], student["course"]))

    def add_student(self):
        name = self.name_entry.get()
        student_id = self.id_entry.get()
        course = self.course_entry.get()

        if name and student_id and course:
            student = {"name": name, "id": student_id, "course": course}
            self.students.append(student)
            self.tree.insert("", "end", values=(name, student_id, course))
            self.save_data()
            self.name_entry.delete(0, tk.END)
            self.id_entry.delete(0, tk.END)
            self.course_entry.delete(0, tk.END)

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump(self.students, f, indent=4)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentRegistryApp(root)
    root.mainloop()
