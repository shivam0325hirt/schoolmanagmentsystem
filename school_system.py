import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class SchoolManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("School Management System")
        self.root.geometry("1350x700+0+0")

        # Variables for data entry
        self.roll_no = tk.StringVar()
        self.name = tk.StringVar()
        self.email = tk.StringVar()
        self.gender = tk.StringVar()
        self.contact = tk.StringVar()
        self.dob = tk.StringVar()
        self.search_by = tk.StringVar()
        self.search_txt = tk.StringVar()

        # Title
        title = tk.Label(self.root, text="SCHOOL MANAGEMENT SYSTEM", bd=10, relief=tk.GROOVE, 
                         font=("times new roman", 40, "bold"), bg="navy", fg="white")
        title.pack(side=tk.TOP, fill=tk.X)

        # ----- Manage Frame (Left) -----
        Manage_Frame = tk.Frame(self.root, bd=4, relief=tk.RIDGE, bg="crimson")
        Manage_Frame.place(x=20, y=100, width=450, height=580)

        m_title = tk.Label(Manage_Frame, text="Manage Students", bg="crimson", fg="white", 
                           font=("times new roman", 30, "bold"))
        m_title.grid(row=0, columnspan=2, pady=20)

        # Labels and Entry Fields
        labels = ["Roll No.", "Name", "Email", "Gender", "Contact", "D.O.B", "Address"]
        vars = [self.roll_no, self.name, self.email, self.gender, self.contact, self.dob]
        
        for i, text in enumerate(labels[:-1]):
            lbl = tk.Label(Manage_Frame, text=text, bg="crimson", fg="white", font=("times new roman", 20, "bold"))
            lbl.grid(row=i+1, column=0, pady=10, padx=20, sticky="w")
            
            if text == "Gender":
                combo_gender = ttk.Combobox(Manage_Frame, textvariable=self.gender, font=("times new roman", 13, "bold"), state="readonly")
                combo_gender['values'] = ("Male", "Female", "Other")
                combo_gender.grid(row=i+1, column=1, pady=10, padx=20, sticky="w")
            else:
                entry = tk.Entry(Manage_Frame, textvariable=vars[i], font=("times new roman", 15, "bold"), bd=5, relief=tk.GROOVE)
                entry.grid(row=i+1, column=1, pady=10, padx=20, sticky="w")

        lbl_address = tk.Label(Manage_Frame, text="Address", bg="crimson", fg="white", font=("times new roman", 20, "bold"))
        lbl_address.grid(row=7, column=0, pady=10, padx=20, sticky="w")
        self.txt_Address = tk.Text(Manage_Frame, width=30, height=4, font=("", 10))
        self.txt_Address.grid(row=7, column=1, pady=10, padx=20, sticky="w")

        # Button Frame
        btn_Frame = tk.Frame(Manage_Frame, bd=4, relief=tk.RIDGE, bg="crimson")
        btn_Frame.place(x=15, y=500, width=420)

        tk.Button(btn_Frame, text="Add", width=10, command=self.add_students).grid(row=0, column=0, padx=10, pady=10)
        tk.Button(btn_Frame, text="Update", width=10, command=self.update_data).grid(row=0, column=1, padx=10, pady=10)
        tk.Button(btn_Frame, text="Delete", width=10, command=self.delete_data).grid(row=0, column=2, padx=10, pady=10)
        tk.Button(btn_Frame, text="Clear", width=10, command=self.clear).grid(row=0, column=3, padx=10, pady=10)

        # ----- Detail Frame (Right) -----
        Detail_Frame = tk.Frame(self.root, bd=4, relief=tk.RIDGE, bg="crimson")
        Detail_Frame.place(x=500, y=100, width=800, height=580)

        lbl_search = tk.Label(Detail_Frame, text="Search By", bg="crimson", fg="white", font=("times new roman", 20, "bold"))
        lbl_search.grid(row=0, column=0, pady=10, padx=20, sticky="w")

        combo_search = ttk.Combobox(Detail_Frame, textvariable=self.search_by, width=10, font=("times new roman", 13, "bold"), state="readonly")
        combo_search['values'] = ("Roll_No", "Name", "Contact")
        combo_search.grid(row=0, column=1, padx=20, pady=10)

        txt_search = tk.Entry(Detail_Frame, textvariable=self.search_txt, width=20, font=("times new roman", 10, "bold"), bd=5, relief=tk.GROOVE)
        txt_search.grid(row=0, column=2, padx=20, pady=10, sticky="w")

        tk.Button(Detail_Frame, text="Search", width=10, pady=5, command=self.search_data).grid(row=0, column=3, padx=10, pady=10)
        tk.Button(Detail_Frame, text="Show All", width=10, pady=5, command=self.fetch_data).grid(row=0, column=4, padx=10, pady=10)

        # Table Frame
        Table_Frame = tk.Frame(Detail_Frame, bd=4, relief=tk.RIDGE, bg="white")
        Table_Frame.place(x=10, y=70, width=760, height=480)

        scroll_x = tk.Scrollbar(Table_Frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(Table_Frame, orient=tk.VERTICAL)
        self.Student_table = ttk.Treeview(Table_Frame, columns=("roll", "name", "email", "gender", "contact", "dob", "Address"), 
                                         xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.Student_table.xview)
        scroll_y.config(command=self.Student_table.yview)

        self.Student_table.heading("roll", text="Roll No.")
        self.Student_table.heading("name", text="Name")
        self.Student_table.heading("email", text="Email")
        self.Student_table.heading("gender", text="Gender")
        self.Student_table.heading("contact", text="Contact")
        self.Student_table.heading("dob", text="D.O.B")
        self.Student_table.heading("Address", text="Address")
        self.Student_table['show'] = 'headings'
        self.Student_table.pack(fill=tk.BOTH, expand=1)
        self.Student_table.bind("<ButtonRelease-1>", self.get_cursor)
        
        self.create_db()
        self.fetch_data()

    def create_db(self):
        con = sqlite3.connect("stm.db")
        cur = con.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS students(roll_no INTEGER PRIMARY KEY, name TEXT, email TEXT, gender TEXT, contact TEXT, dob TEXT, address TEXT)")
        con.commit()
        con.close()

    def add_students(self):
        if self.roll_no.get() == "" or self.name.get() == "":
            messagebox.showerror("Error", "All fields are required!")
        else:
            con = sqlite3.connect("stm.db")
            cur = con.cursor()
            cur.execute("INSERT INTO students VALUES(?,?,?,?,?,?,?)", (
                self.roll_no.get(), self.name.get(), self.email.get(), self.gender.get(),
                self.contact.get(), self.dob.get(), self.txt_Address.get('1.0', tk.END)
            ))
            con.commit()
            self.fetch_data()
            self.clear()
            con.close()
            messagebox.showinfo("Success", "Record has been inserted")

    def fetch_data(self):
        con = sqlite3.connect("stm.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM students")
        rows = cur.fetchall()
        if len(rows) != 0:
            self.Student_table.delete(*self.Student_table.get_children())
            for row in rows:
                self.Student_table.insert('', tk.END, values=row)
            con.commit()
        con.close()

    def clear(self):
        self.roll_no.set("")
        self.name.set("")
        self.email.set("")
        self.gender.set("")
        self.contact.set("")
        self.dob.set("")
        self.txt_Address.delete("1.0", tk.END)

    def get_cursor(self, ev):
        cursor_row = self.Student_table.focus()
        contents = self.Student_table.item(cursor_row)
        row = contents['values']
        self.roll_no.set(row[0])
        self.name.set(row[1])
        self.email.set(row[2])
        self.gender.set(row[3])
        self.contact.set(row[4])
        self.dob.set(row[5])
        self.txt_Address.delete("1.0", tk.END)
        self.txt_Address.insert(tk.END, row[6])

    def update_data(self):
        con = sqlite3.connect("stm.db")
        cur = con.cursor()
        cur.execute("UPDATE students SET name=?, email=?, gender=?, contact=?, dob=?, address=? WHERE roll_no=?", (
            self.name.get(), self.email.get(), self.gender.get(), self.contact.get(),
            self.dob.get(), self.txt_Address.get('1.0', tk.END), self.roll_no.get()
        ))
        con.commit()
        self.fetch_data()
        self.clear()
        con.close()

    def delete_data(self):
        con = sqlite3.connect("stm.db")
        cur = con.cursor()
        cur.execute("DELETE FROM students WHERE roll_no=?", (self.roll_no.get(),))
        con.commit()
        con.close()
        self.fetch_data()
        self.clear()

    def search_data(self):
        con = sqlite3.connect("stm.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM students WHERE " + str(self.search_by.get()) + " LIKE '%" + str(self.search_txt.get()) + "%'")
        rows = cur.fetchall()
        if len(rows) != 0:
            self.Student_table.delete(*self.Student_table.get_children())
            for row in rows:
                self.Student_table.insert('', tk.END, values=row)
            con.commit()
        con.close()

if __name__ == "__main__":
    root = tk.Tk()
    obj = SchoolManagementSystem(root)
    root.mainloop()