#importing modules 
import tkinter as tk
from tkinter import messagebox
import sqlite3
from PIL import Image, ImageTk   # for showing images

# Function to show images inside the analysis window
def show_image(filename):
    try:
        img = Image.open(filename)
        img.thumbnail((750, 550))   # keep aspect ratio, no crop
        img_tk = ImageTk.PhotoImage(img)

        image_label.config(image=img_tk)   # update existing label
        image_label.image = img_tk         # keep reference
    except Exception as e:
        messagebox.showerror("Error", f"Could not load image: {e}")

# Function to open analysis window after login
def open_analysis_window():
    global image_label
    win = tk.Toplevel(root)
    win.title("Netflix Analysis Project")
    win.geometry("900x900")
    win.configure(bg="black")

    # Netflix logo
    logo = Image.open("images/netflix_logo.png")
    logo.thumbnail((200, 100))
    logo_tk = ImageTk.PhotoImage(logo)
    tk.Label(win, image=logo_tk, bg="black").pack(pady=10)
    win.logo_image = logo_tk   # keep reference

    # Heading
    tk.Label(win, text="Netflix Analysis Dashboard",
             font=("Arial Black", 20,"bold"),
             fg="white", bg="black").pack(pady=10)

    # Main frame split into sidebar + image area
    main_frame = tk.Frame(win, bg="black")
    main_frame.pack(fill="both", expand=True)

    # Sidebar for buttons (left side)
    sidebar = tk.Frame(main_frame, bg="black")
    sidebar.pack(side="left", fill="y", padx=30, pady=20)

    # Image display area (right side, large)
    frame = tk.Frame(main_frame, bg="white", relief="sunken", bd=3)
    frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)
    image_label = tk.Label(frame, bg="white")
    image_label.pack(expand=True)

    # Helper to create styled buttons
    def make_button(text, file):
        def on_click():
            show_image(file)

        btn = tk.Button(sidebar, text=text,
                        bg="#E50914", fg="white",
                        font=("Arial", 12, "bold"),
                        width=20, height=2,
                        command=on_click)
        btn.pack(pady=5, fill="x")

        # Hover effect
        def on_enter(e): e.widget['background'] = 'darkred'
        def on_leave(e): e.widget['background'] = '#E50914'
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

    # Buttons in sidebar
    make_button("Top Languages", "images/Top 10 Languages.png")
    make_button("Most Popular Show", "images/Top 10 Most popular shows.png")
    make_button("Most Voted Show", "images/Top 10 Most Voted shows.png")
    make_button("Ratings Distribution", "images/Ratings distribution.png")
    make_button("Releases per Year", "images/Releases per year.png")
    make_button("Average Popularity", "images/Average popularity per year.png")
    make_button("Popularity vs Ratings", "images/Popularity vs rating.png")
    make_button("Genre Analysis", "images/Genre Analysis.png")
    make_button("Correlation Analysis", "images/Correlation Analysis.png")

# Login function
def login():
    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please enter Username and Password")
        return

    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cur.fetchone()
    conn.close()

    if user:
        open_analysis_window()   # open analysis window
    else:
        messagebox.showerror("Error", "Invalid Username or Password")

# Main login window
root = tk.Tk()
root.title("Login Form")
root.geometry("350x250")
root.configure(bg="skyblue")

tk.Label(root, text="Username",fg="#0A1F44",bg="skyblue",font=("Arial",12,"bold")).pack(pady=5)
username_entry = tk.Entry(root, width=25)
username_entry.pack()

tk.Label(root, text="Password",fg="#0A1F44",bg="skyblue",font=("Arial",12,"bold")).pack(pady=5)
password_entry = tk.Entry(root, width=25, show="*")
password_entry.pack()

tk.Button(root, text="Login", width=15, command=login).pack(pady=20)

root.mainloop()


