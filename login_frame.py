import tkinter as tk
from tkinter import messagebox
from functions import login

def create_login_frame(root, show_register_frame, show_main_menu):
    login_frame = tk.Frame(root, bg="#f0f0f0")

    # Username Label and Entry
    tk.Label(login_frame, text="Username:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
    login_username_entry = tk.Entry(login_frame, font=("Arial", 12), width=30)
    login_username_entry.pack(pady=5)

    # Password Label and Entry
    tk.Label(login_frame, text="Password:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
    login_password_entry = tk.Entry(login_frame, font=("Arial", 12), show="*", width=30)
    login_password_entry.pack(pady=5)

    # Login Button
    def on_login_button_click():
        username = login_username_entry.get()
        password = login_password_entry.get()
        print(f"Username: '{username}', Password: '{password}'")  # Debugging output
        if login(username, password):  # Assuming `login` returns True/False
            login_frame.pack_forget()  # Hide the login frame
            show_main_menu()  # Show the main menu frame
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    tk.Button(
        login_frame,
        text="Login",
        command=on_login_button_click,
        font=("Arial", 10, "bold"),
        bg="#4CAF50",
        fg="white",
        relief="raised",
        width=20,
    ).pack(pady=10)

    # Register Button
    tk.Button(
        login_frame,
        text="Register here",
        command=show_register_frame,
        font=("Arial", 10, "bold"),
        bg="#008CBA",
        fg="white",
        relief="raised",
        width=20,
    ).pack(pady=5)

    return login_frame
