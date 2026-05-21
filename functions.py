import hashlib
# from tkinter import ttk
from tkinter import messagebox
from db_conn import db_conn

def register_user(register_username, register_password):
    # Validate the input fields
    if not register_username or not register_password:
        messagebox.showerror("Registration", "Username and Password cannot be empty.")
        return False

    if len(register_password) < 6:
        messagebox.showerror("Registration", "Password must be at least 6 characters long.")
        return False

    # Hash the password (important for security)
    hashed_password = hashlib.sha256(register_password.encode()).hexdigest()
    print(f"Username: {register_username}, Hashed Password: {hashed_password}")
    conn = db_conn()  # Connect to the database
    cursor = conn.cursor()

    try:
        # Check if the username already exists
        cursor.execute("SELECT * FROM users WHERE username = ?", (register_username,))
        user = cursor.fetchone()

        if user:
            messagebox.showerror("Registration", "Username already exists.")
        else:
            # Insert the new user into the database
            cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (register_username, hashed_password))
            conn.commit()
            messagebox.showinfo("Registration", "User registered successfully!")
            return True
    except Exception as e:
        messagebox.showerror("Registration", f"Error: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def login(username, password):
    # Hash the password (for comparison with the stored hash)
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print(f"Username: {username}, Hashed Password: {hashed_password}")
    conn = db_conn()  # Connect to the database
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT * FROM users WHERE username = ? AND password_hash = ?", (username, hashed_password))
        user = cursor.fetchone()

        if user:
            messagebox.showinfo("Login", "Login Successful!")
            
            return True
        else:
            messagebox.showerror("Login", "Invalid username or password.")
            return False
    except Exception as e:
        messagebox.showerror("Login", f"Error: {e}")
        return False
    finally:
        cursor.close()
        conn.close()

def add_athlete_to_db(name, training_plan, weekly_fee, current_weight, competition_category):
    try:
        conn = db_conn()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO athletes (name, training_plan, weekly_fee, current_weight, competition_category)
            VALUES (?, ?, ?, ?, ?)
        """, (name, training_plan, weekly_fee, current_weight, competition_category))

        conn.commit()
        return True, "Athlete added successfully!"
    except Exception as e:
        return False, f"Failed to add athlete: {e}"
    finally:
        cursor.close()
        conn.close()
# Function to update weekly fee based on training plan
def update_weekly_fee(training_plan_var, weekly_fee_var):
    selected_plan = training_plan_var.get()
    if selected_plan == "Beginner":
        weekly_fee_var.set("£25.00")
    elif selected_plan == "Intermediate":
        weekly_fee_var.set("£30.00")
    elif selected_plan == "Elite":
        weekly_fee_var.set("£35.00")

# Function to update competition category based on weight
def update_competition_category(current_weight_entry, competition_category_var):
    weight = current_weight_entry.get()
    try:
        weight = float(weight)
        if weight > 100:
            competition_category_var.set("Heavyweight")
        elif weight > 90:
            competition_category_var.set("Light-Heavyweight")
        elif weight > 81:
            competition_category_var.set("Middleweight")
        elif weight > 73:
            competition_category_var.set("Light-Middleweight")
        elif weight > 66:
            competition_category_var.set("Lightweight")
        else:
            competition_category_var.set("Flyweight")
    except ValueError:
        competition_category_var.set("Flyweight")

# Save changes made to the athlete details
# def update_athlete(athlete_id, name, training_plan, weekly_fee, current_weight, competition_category):
#     try:
#         conn = db_conn()
#         cursor = conn.cursor()
#         cursor.execute("""
#             UPDATE athletes
#             SET name=?, training_plan=?, weekly_fee=?, current_weight=?, competition_category=?
#             WHERE athlete_id=?
#         """, (name, training_plan, weekly_fee, current_weight, competition_category, athlete_id))
#         conn.commit()
#         cursor.close()
#         conn.close()
#         return True, "Athlete updated successfully."
#     except Exception as e:
#         return False, str(e)
