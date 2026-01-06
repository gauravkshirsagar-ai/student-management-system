import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import time
import threading

DB_NAME = "students.db"

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
            id TEXT PRIMARY KEY,
            name TEXT,
            grade TEXT,
            stream TEXT
        )
    """)
    conn.commit()
    conn.close()

def id_exists(sid):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM students WHERE id=?", (sid,))
    result = cur.fetchone()
    conn.close()
    return result is not None

# ---------------- LOADING ANIMATION ----------------
def show_loader(parent, text="Loading..."):
    loader = tk.Toplevel(parent)
    loader.overrideredirect(True)
    loader.configure(bg="#1e293b")

    w, h = 300, 120
    x = parent.winfo_screenwidth()//2 - w//2
    y = parent.winfo_screenheight()//2 - h//2
    loader.geometry(f"{w}x{h}+{x}+{y}")

    box = tk.Frame(loader, bg="#0ea5e9", bd=0)
    box.place(relx=0.5, rely=0.5, anchor="center", width=260, height=80)

    lbl = tk.Label(box, text=text, fg="white", bg="#0ea5e9",
                   font=("Segoe UI", 14, "bold"))
    lbl.pack(expand=True)

    return loader

# ---------------- MAIN APP ----------------
class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("900x500")
        self.root.configure(bg="#020617")

        self.main_menu()

    # ---------- MAIN MENU ----------
    def main_menu(self):
        self.clear()

        tk.Label(self.root, text="Student Management System",
                 fg="white", bg="#020617",
                 font=("Segoe UI", 22, "bold")).pack(pady=30)

        self.btn("+ Add Student", self.open_add).pack(pady=10)
        self.btn("🔍 Search Student", self.open_search).pack(pady=10)
        self.btn("❌ Exit", self.root.quit).pack(pady=10)

    def btn(self, text, cmd):
        return tk.Button(self.root, text=text, command=lambda: self.transition(cmd),
                         font=("Segoe UI", 12, "bold"),
                         bg="#2563eb", fg="white",
                         width=20, height=2, bd=0, activebackground="#1d4ed8")

    # ---------- PAGE TRANSITION ----------
    def transition(self, target):
        loader = show_loader(self.root, "Loading...")
        def task():
            time.sleep(1.5)
            loader.destroy()
            target()
        threading.Thread(target=task).start()

    # ---------- ADD STUDENT ----------
    def open_add(self):
        self.clear()

        self.back_btn()

        tk.Label(self.root, text="Add Student",
                 fg="white", bg="#020617",
                 font=("Segoe UI", 18, "bold")).pack(pady=10)

        frame = tk.Frame(self.root, bg="#020617")
        frame.pack()

        self.e_id = self.field(frame, "Student ID")
        self.e_name = self.field(frame, "Name")
        self.e_grade = self.field(frame, "Grade")
        self.e_stream = self.field(frame, "Stream")

        tk.Button(frame, text="➕ Add",
                  command=self.add_student,
                  bg="#16a34a", fg="white",
                  font=("Segoe UI", 11, "bold"),
                  width=15).pack(pady=15)

    def add_student(self):
        sid = self.e_id.get().strip()
        name = self.e_name.get().strip()
        grade = self.e_grade.get().strip()
        stream = self.e_stream.get().strip()

        if not sid or not name or not grade or not stream:
            messagebox.showwarning("Missing", "All fields required")
            return

        if id_exists(sid):
            messagebox.showerror("Error", "ID already exists")
            return

        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("INSERT INTO students VALUES (?,?,?,?)",
                    (sid, name, grade, stream))
        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Student added successfully")

    # ---------- SEARCH / DELETE ----------
    def open_search(self):
        self.clear()
        self.back_btn()

        tk.Label(self.root, text="Search Student",
                 fg="white", bg="#020617",
                 font=("Segoe UI", 18, "bold")).pack(pady=10)

        top = tk.Frame(self.root, bg="#020617")
        top.pack()

        self.s_id = self.field(top, "Student ID")
        self.s_stream = self.field(top, "Stream")

        tk.Button(top, text="Search",
                  command=self.search_student,
                  bg="#2563eb", fg="white",
                  width=12).pack(pady=5)

        tk.Button(top, text="Delete Selected",
                  command=self.delete_student,
                  bg="#dc2626", fg="white",
                  width=15).pack(pady=5)

        self.table = ttk.Treeview(self.root,
                                  columns=("ID","Name","Grade","Stream"),
                                  show="headings", height=6)
        for col in ("ID","Name","Grade","Stream"):
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")
        self.table.pack(pady=15)

        self.table.bind("<Up>", self.move_up)
        self.table.bind("<Down>", self.move_down)

    def search_student(self):
        for i in self.table.get_children():
            self.table.delete(i)

        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("""
            SELECT * FROM students
            WHERE id LIKE ? AND stream LIKE ?
        """, (f"%{self.s_id.get()}%", f"%{self.s_stream.get()}%"))

        for row in cur.fetchall():
            self.table.insert("", "end", values=row)
        conn.close()

    def delete_student(self):
        selected = self.table.focus()
        if not selected:
            return
        sid = self.table.item(selected)["values"][0]

        if not messagebox.askyesno("Confirm", "Delete this student?"):
            return

        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()
        cur.execute("DELETE FROM students WHERE id=?", (sid,))
        conn.commit()
        conn.close()

        self.search_student()

    # ---------- KEYBOARD ----------
    def move_up(self, e):
        sel = self.table.selection()
        if sel:
            self.table.focus(self.table.prev(sel[0]))
            self.table.selection_set(self.table.prev(sel[0]))

    def move_down(self, e):
        sel = self.table.selection()
        if sel:
            self.table.focus(self.table.next(sel[0]))
            self.table.selection_set(self.table.next(sel[0]))

    # ---------- UI HELPERS ----------
    def field(self, parent, text):
        tk.Label(parent, text=text, fg="white",
                 bg="#020617").pack()
        e = tk.Entry(parent, width=30)
        e.pack(pady=5)
        return e

    def back_btn(self):
        tk.Button(self.root, text="⬅ Back",
                  command=lambda: self.transition(self.main_menu),
                  bg="#334155", fg="white",
                  bd=0).pack(anchor="w", padx=10, pady=5)

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

# ---------------- RUN ----------------
if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
