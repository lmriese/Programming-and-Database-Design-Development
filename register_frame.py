import tkinter as tk
from tkinter import messagebox
from functions import register_user

def create_register_frame(root, show_login_frame):
    register_frame = tk.Frame(root, bg="#f0f0f0")

    tk.Label(register_frame, text="Username:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
    register_username_entry = tk.Entry(register_frame, font=("Arial", 12), width=30)
    register_username_entry.pack(pady=5)

    tk.Label(register_frame, text="Password:", bg="#f0f0f0", font=("Arial", 12)).pack(pady=5)
    register_password_entry = tk.Entry(register_frame, font=("Arial", 12), show="*", width=30)
    register_password_entry.pack(pady=5)

    def on_register_button_click():
        register_username = register_username_entry.get()
        register_password = register_password_entry.get()
        print(f"Username: '{register_username}', Password: '{register_password}'")
        if register_user(register_username, register_password):
            show_login_frame()

    tk.Button(
        register_frame,
        text="Register",
        command=on_register_button_click,
        font=("Arial", 10, "bold"),
        bg="#4CAF50",
        fg="white",
        relief="raised",
        width=20,
    ).pack(pady=10)

    tk.Button(
        register_frame,
        text="Back to Login",
        command=show_login_frame,
        font=("Arial", 10, "bold"),
        bg="#f44336",
        fg="white",
        relief="raised",
        width=20,
    ).pack(pady=5)

    return register_frame
