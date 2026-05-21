import tkinter as tk
from tkinter import messagebox, ttk
import pyodbc
import datetime
from db_conn import db_conn
from private_coaching_functions import (
    fetch_all_athletes, 
    fetch_weekly_coaching_hours, 
    add_coaching_hours, 
    fetch_coaching_records, 
    delete_coaching_record,
)

# Function to create the private coaching management frame
def create_private_coaching_frame(root):
    private_coaching_frame = tk.Frame(root)
    private_coaching_frame.pack(fill="both", expand=True, padx=20, pady=20)

    # Title label
    tk.Label(private_coaching_frame, text="Manage Private Coaching Hours", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=20)

    # Fetch list of athletes for the dropdown
    athletes = fetch_all_athletes()
    athlete_display = [f"{athlete[1]} - {athlete[2]}" for athlete in athletes]  # Assuming [1] is Name and [2] is Category

    # Athlete selection
    tk.Label(private_coaching_frame, text="Select Athlete").grid(row=1, column=0, pady=5, sticky="w")
    athlete_combobox = ttk.Combobox(private_coaching_frame, values=athlete_display, width=30)
    athlete_combobox.grid(row=1, column=1, pady=5)

    tk.Label(private_coaching_frame, text="Enter Coaching Hours").grid(row=2, column=0, pady=5, sticky="w")
    hours_entry = tk.Entry(private_coaching_frame, width=30)
    hours_entry.grid(row=2, column=1, pady=5)

    # Coaching fee entry (initially empty, will be updated)
    tk.Label(private_coaching_frame, text="Enter Coaching Fee").grid(row=3, column=0, pady=5, sticky="w")
    fee_entry = tk.Entry(private_coaching_frame, width=30)
    fee_entry.grid(row=3, column=1, pady=5)

    # Coaching date entry
    tk.Label(private_coaching_frame, text="Select Coaching Date").grid(row=4, column=0, pady=5, sticky="w")
    date_entry = tk.Entry(private_coaching_frame, width=30)
    date_entry.grid(row=4, column=1, pady=5)
    date_entry.insert(0, datetime.date.today().strftime("%Y-%m-%d"))  # Default to today's date

    # Fetch and display coaching records for editing
    coaching_tree = ttk.Treeview(private_coaching_frame, columns=("ID","Athlete", "Hours", "Fee", "Date"), show="headings")
    coaching_tree.grid(row=1, column=2, rowspan=4, pady=20, padx=10, sticky="nsew")

    coaching_tree.heading("ID", text="ID")  # Add ID heading
    coaching_tree.column("ID", width=0, stretch=False)
    coaching_tree.heading("Athlete", text="Athlete")
    coaching_tree.heading("Hours", text="Coaching Hours")
    coaching_tree.heading("Fee", text="Coaching Fee")
    coaching_tree.heading("Date", text="Coaching Date")

    def update_coaching_fee(*args):
        try:
            hours = float(hours_entry.get())  # Get hours from the entry field
            fee = hours * 9.50  # Calculate coaching fee
            fee_entry.delete(0, tk.END)  # Clear the fee entry field
            fee_entry.insert(0, f"{fee:.2f}")  # Insert calculated fee
        except ValueError:
            fee_entry.delete(0, tk.END)  # If input is invalid, clear the fee entry

    # Bind the update function to the hours entry field (triggered whenever the user types)
    hours_entry.bind("<KeyRelease>", update_coaching_fee)

    def update_coaching_table():
        for row in coaching_tree.get_children():
            coaching_tree.delete(row)

        # Fetch and display all coaching records
        coaching_records = fetch_coaching_records()
        for record in coaching_records:
            athlete_name = f"{record[1]} - {record[2]}"  
            coaching_tree.insert("", "end", values=(record[0], athlete_name, record[4], record[5], record[6]))

    update_coaching_table()

    # Add Coaching Hours
    def add_coaching_hours_to_athlete():
        selected_display = athlete_combobox.get()
        additional_hours = hours_entry.get()
        coaching_fee = fee_entry.get()  # Get the value from the fee entry
        coaching_date = date_entry.get()

        if not selected_display or not additional_hours or not coaching_fee or not coaching_date:
            messagebox.showwarning("Input Error", "Please fill in all the fields.")
            return

        try:
            additional_hours = int(additional_hours)
            coaching_fee = float(coaching_fee)  # Convert the fee to float
            datetime.datetime.strptime(coaching_date, "%Y-%m-%d")  # Validate date format
        except ValueError:
            messagebox.showwarning("Input Error", "Please enter valid numbers for hours, fee, and a valid date.")
            return

        # Get athlete ID from combobox selection
        selected_athlete = next(
            (athlete for athlete in athletes if f"{athlete[1]} - {athlete[2]}" == selected_display),
            None
        )

        if selected_athlete:
            athlete_id = selected_athlete[0]
            total_hours = fetch_weekly_coaching_hours(athlete_id, coaching_date)

            # Check if total coaching hours exceed weekly limit (5 hours)
            if total_hours + additional_hours > 5:
                messagebox.showwarning(
                    "Limit Exceeded",
                    f"Cannot add {additional_hours} hours. Maximum limit is {5 - total_hours} more hours this week."
                )
            else:
                # Add coaching hours
                if add_coaching_hours(athlete_id, additional_hours, coaching_fee, coaching_date):
                    messagebox.showinfo("Success", f"{additional_hours} coaching hours successfully added.")
                    update_coaching_table()
                else:
                    messagebox.showerror("Error", "Failed to add coaching hours.")
        else:
            messagebox.showwarning("Error", "Athlete not found.")


    def handle_delete_coaching_record():
        selected_item = coaching_tree.selection()  # Get the selected item in the TreeView
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a record to delete.")
            return

        # Get the values of the selected item
        selected_values = coaching_tree.item(selected_item, "values")
        coaching_id = selected_values[0]  # Assuming the first column is coaching_id

        # Confirm deletion
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?")
        if confirm:
            if delete_coaching_record(coaching_id):
                messagebox.showinfo("Success", "Coaching record deleted successfully.")
                update_coaching_table()
            else:
                messagebox.showerror("Error", "Failed to delete coaching record.")

    # Buttons for Add and Delete
    action_frame = tk.Frame(private_coaching_frame)
    action_frame.grid(row=5, column=0, columnspan=3, pady=10)

    add_button = tk.Button(action_frame, text="Add Coaching Schedule", command=add_coaching_hours_to_athlete, bg="#4CAF50", fg="white")
    add_button.grid(row=0, column=0, padx=10)
    delete_button = tk.Button(action_frame, text="Delete Coaching Schedule", command=handle_delete_coaching_record, bg="#FF6347", fg="white")
    delete_button.grid(row=0, column=1, padx=10)
    

    return private_coaching_frame
