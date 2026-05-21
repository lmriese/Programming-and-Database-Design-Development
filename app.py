import tkinter as tk
from login_frame import create_login_frame
from register_frame import create_register_frame
from main_menu_frame import create_main_menu_frame
from show_info_frame import create_info_frame

def show_frame(frame):
    """Show the specified frame by raising it to the top."""
    frame.tkraise()


def show_main_menu():
    """Switch to the main menu frame."""
    show_frame(frames["main_menu"])
    root.geometry("1360x768")  # Resize the window for the main menu

def show_info_frame():
    """Switch to the info frame."""
    show_frame(frames["main_menu"])
    root.geometry("1360x768")  # Resize the window for the main menu
# Initialize the main application window
root = tk.Tk()
root.title("North Sussex Judo Management System")
root.geometry("400x330")  # Initial size for login/register frames
root.configure(bg="#f0f0f0")

# Dictionary to store all frames
frames = {
    "login": create_login_frame(
        root, 
        lambda: show_frame(frames["register"]),  # Switch to register frame
        show_main_menu,  # Switch to main menu after successful login
    ),
    "register": create_register_frame(
        root,
        lambda: show_frame(frames["login"]),  # Switch back to login frame
    ),
    "main_menu": create_main_menu_frame(root),  # Main menu frame
}

# Add frames to the root window
for frame in frames.values():
    frame.place(x=0, y=0, relwidth=1, relheight=1)  # Consistent layout with place()

# Show login frame initially
show_frame(frames["login"])

# Run the main application loop
root.mainloop()
