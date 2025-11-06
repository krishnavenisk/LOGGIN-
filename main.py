# main.py
import tkinter as tk
from tkinter import messagebox
from db import Database

db = Database()

def add_client():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()
    if name:
        db.insert_client(name, phone, email, address)
        messagebox.showinfo("Success", "Client added successfully!")
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        address_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Error", "Name is required!")

root = tk.Tk()
root.title("Interior Design Manager")
root.geometry("400x400")

tk.Label(root, text="Add New Client", font=("Arial", 16)).pack(pady=10)

tk.Label(root, text="Name:").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Phone:").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

tk.Label(root, text="Email:").pack()
email_entry = tk.Entry(root)
email_entry.pack()

tk.Label(root, text="Address:").pack()
address_entry = tk.Entry(root)
address_entry.pack()

tk.Button(root, text="Add Client", command=add_client).pack(pady=10)

root.mainloop()
