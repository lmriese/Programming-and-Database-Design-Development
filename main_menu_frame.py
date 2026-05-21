import tkinter as tk
from tkinter import ttk, messagebox
from db_conn import db_conn

from manage_competitions_frame import create_manage_competitions_frame
from manage_athletes_frame import create_manage_athletes_frame
from private_coaching_frame import create_private_coaching_frame
from manage_reports_frame import create_reports_frame
from show_info_frame import create_info_frame

def create_main_menu_frame(root):
    # Create main menu frame with padding and size
    main_menu_frame = tk.Frame(root, bg="#f0f0f0", padx=20, width=1360, height=768)  # Added padding for left and right margins
    main_menu_frame.pack(fill="both", expand=True)

    # Label for title
    tk.Label(
    main_menu_frame,
    text="Welcome to North Sussex Judo Management",
    bg="#f0f0f0",
    font=("Arial", 14, "bold"),
    ).pack(pady=20)  # Adjust with pady

    # Content frame where different frames will be loaded
    content_frame = tk.Frame(main_menu_frame, bg="#000957", padx=20, pady=100)
    content_frame.place(x=0, y=180, relwidth=1, relheight=0.8)

    # Sample button font and colors
    button_font = ("Arial", 12)
    hover_color = "#45a049"
    normal_color = "#4CAF50"

    def on_button_enter(event):
        event.widget.config(bg=hover_color)

    def on_button_leave(event):
        event.widget.config(bg=normal_color)

    def load_frame(new_frame):
        # Clear any existing frames in the content area
        for widget in content_frame.winfo_children():
            widget.destroy()
        # Pack the new frame
        new_frame.place(fill="both", expand=True)

    def manage_athletes():
        # Clear the content frame before loading new content
        for widget in content_frame.winfo_children():
            widget.destroy()

        # Create and pack the manage athletes frame into the content_frame
        manage_athletes_frame = create_manage_athletes_frame(content_frame)
        manage_athletes_frame.pack(fill="both", expand=True)


    def manage_competitions():
         # Clear the content frame before loading new content
        for widget in content_frame.winfo_children():
            widget.destroy()

        # Create and pack the manage athletes frame into the content_frame
        manage_competition_frame = create_manage_competitions_frame(content_frame)
        manage_competition_frame.pack(fill="both", expand=True)
    
    def manage_coaching():
         # Clear the content frame before loading new content
        for widget in content_frame.winfo_children():
            widget.destroy()

        # Create and pack the manage athletes frame into the content_frame
        private_coaching_frame = create_private_coaching_frame(content_frame)
        private_coaching_frame.pack(fill="both", expand=True)
    def manage_reports():
         # Clear the content frame before loading new content
        for widget in content_frame.winfo_children():
            widget.destroy()

        # Create and pack the manage athletes frame into the content_frame
        manage_reports_frame = create_reports_frame(content_frame)
        manage_reports_frame.pack(fill="both", expand=True)
    def call_info():
         # Clear the content frame before loading new content
        for widget in content_frame.winfo_children():
            widget.destroy()

        # Create and pack the manage athletes frame into the content_frame
        show_info_frame = create_info_frame(content_frame)
        show_info_frame.pack(fill="both", expand=True)

    # Create buttons with commands to load different frames
    buttons = [
        ("Manage Athletes", manage_athletes),
        ("Manage Competitions", manage_competitions),
        ("Private Coaching", manage_coaching),
        ("Generate Reports", manage_reports),
        ("Show Info", call_info),
    ]

    # Create a row for buttons
    button_frame = tk.Frame(main_menu_frame, bg="#f0f0f0")
    button_frame.pack(pady=5)

    for text, command in buttons:
        button = tk.Button(
            button_frame,
            text=text,
            font=button_font,
            bg=normal_color,
            fg="white",
            relief="flat",
            width=20,
            command=command,
        )
        button.pack(side="left", padx=10)  # Use side="left" to arrange buttons horizontally and add horizontal padding
        
        # Bind hover effects
        button.bind("<Enter>", on_button_enter)
        button.bind("<Leave>", on_button_leave)

 

    return main_menu_frame
