#register.py

import tkinter as tk
from tkinter import messagebox
import sqlite3


def register():

    username = username_entry.get()

    password = password_entry.get()

    if username == "" or password == "":

        messagebox.showerror(
            "Error",
            "Please Enter Username and Password"
        )

        return

    connection = sqlite3.connect("users.db")

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=?",
        (username,)
    )

    user = cursor.fetchone()

    if user:

        messagebox.showerror(
            "Error",
            "Username Already Exists"
        )

    else:

        cursor.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username,password)
        )

        connection.commit()

        messagebox.showinfo(
            "Success",
            "Registration Successful"
        )

        username_entry.delete(0, tk.END)

        password_entry.delete(0, tk.END)

    connection.close()


root = tk.Tk()

root.title("Registration Form")

root.geometry("350x250")
root.configure(bg="skyblue")


username_label = tk.Label(root,text="Username",fg="#0A1F44",bg="skyblue",font=("Arial",12,"bold"))
username_label.pack(pady=5)

username_entry = tk.Entry(root,width=25)
username_entry.pack()


password_label = tk.Label(root,text="Password",fg="#0A1F44",bg="skyblue",font=("Arial",12,"bold"))
password_label.pack(pady=5)

password_entry = tk.Entry(root,width=25,show="*")
password_entry.pack()


register_button = tk.Button(
    root,
    text="Register",
    width=15,
    command=register
)

register_button.pack(pady=20)


root.mainloop()