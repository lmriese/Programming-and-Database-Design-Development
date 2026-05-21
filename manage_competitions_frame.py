import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk
from competition_functions import (
    get_second_saturday,
    save_competition,
    fetch_competitions,
    delete_competition,
    update_competition,
    fetch_participants,
    add_participant,
    delete_participant,
    fetch_all_athletes,
    fetch_competition_details,
)

def create_manage_competitions_frame(root):
    manage_competitions_frame = tk.Frame(root, bg="#f0f0f0", padx=20, width=1360, height=768)
    manage_competitions_frame.pack(fill="both", expand=True)
    
    tk.Label(
        manage_competitions_frame,
        text="Manage Competitions",
        bg="#f0f0f0",
        font=("Arial", 14, "bold"),
    ).pack(pady=20)
 
    # Function to create competition form
    def create_competition_form():
        competition_form_window = tk.Toplevel(root)
        competition_form_window.title("Add Competition")
        competition_form_window.geometry("400x400")
        competition_form_window.configure(bg="#f0f0f0")

        tk.Label(competition_form_window, text="Enter Competition Details", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        # Entry for competition name
        name_label = tk.Label(competition_form_window, text="Competition Name", bg="#f0f0f0")
        name_label.pack(pady=5)
        name_entry = tk.Entry(competition_form_window, width=30)
        name_entry.pack(pady=5)

        # Entry for competition date
        date_label = tk.Label(competition_form_window, text="Competition Date (YYYY-MM-DD)", bg="#f0f0f0")
        date_label.pack(pady=5)
        date_entry = tk.Entry(competition_form_window, width=30)
        date_entry.pack(pady=5)

        # Dropdown for weight class selection
        weight_class_label = tk.Label(competition_form_window, text="Weight Class", bg="#f0f0f0")
        weight_class_label.pack(pady=5)
        weight_classes = ["Flyweight", "Lightweight", "Light-Middleweight", "Middleweight", "Light-Heavyweight", "Heavyweight"]
        weight_class_dropdown = tk.StringVar()
        weight_class_dropdown.set(weight_classes[0])  # Set default value
        weight_class_menu = tk.OptionMenu(competition_form_window, weight_class_dropdown, *weight_classes)
        weight_class_menu.pack(pady=5)

        # Function to save competition
        def save_competition_form():
            name = name_entry.get()
            date_str = date_entry.get()
            weight_class = weight_class_dropdown.get()  # Get selected weight class

            try:
                # Convert date string to datetime object
                competition_date = datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Invalid Date", "Please enter a valid date in YYYY-MM-DD format.")
                return

            # Get the second Saturday of the competition month
            second_saturday = get_second_saturday(competition_date.year, competition_date.month)

            if competition_date.date() != second_saturday:
                messagebox.showerror("Invalid Date", "Competitions can only be held on the second Saturday of each month.")
                return

            # Save competition if the date is valid
            save_competition(name, date_str, weight_class, root)
            competition_form_window.destroy()  # Close form window
            update_competitions_table()  # Update table after saving

        save_button = tk.Button(competition_form_window, text="Save Competition", command=save_competition_form, bg="#4CAF50", fg="white", font=("Arial", 10), padx=10, pady=5)
        save_button.pack(pady=20)

    # Create competition management buttons
    action_buttons_frame = tk.Frame(manage_competitions_frame, bg="#f0f0f0")
    action_buttons_frame.pack(pady=10)

    add_competition_button = tk.Button(action_buttons_frame, text="Create Competition", command=create_competition_form,
                                    bg="#4CAF50", fg="white", relief="raised", font=("Arial", 10), padx=10, pady=5)
    add_competition_button.grid(row=0, column=0, padx=10, pady=5)
    
    # Edit competition button
    def edit_selected_competition():
        # Get the selected competition from the table
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a competition to edit.")
            return

        competition_values = treeview.item(selected_item, "values")
        competition_id = competition_values[0]  # Get the competition ID

        # Create a form to edit competition
        edit_form_window = tk.Toplevel(root)
        edit_form_window.title("Edit Competition")
        edit_form_window.geometry("400x400")
        edit_form_window.configure(bg="#f0f0f0")

        tk.Label(edit_form_window, text="Edit Competition Details", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        # Entry for competition name
        name_label = tk.Label(edit_form_window, text="Competition Name", bg="#f0f0f0")
        name_label.pack(pady=5)
        name_entry = tk.Entry(edit_form_window, width=30)
        name_entry.insert(0, competition_values[1])  # Prefill with existing name
        name_entry.pack(pady=5)

        # Entry for competition date
        date_label = tk.Label(edit_form_window, text="Competition Date (YYYY-MM-DD)", bg="#f0f0f0")
        date_label.pack(pady=5)
        date_entry = tk.Entry(edit_form_window, width=30)
        date_entry.insert(0, competition_values[2])  # Prefill with existing date
        date_entry.pack(pady=5)
        # Static list of weight classes
        weight_classes = [
        "Flyweight", "Lightweight", "Light-Middleweight", 
        "Middleweight", "Light-Heavyweight", "Heavyweight"
        ]
        # Dropdown for selecting weight class
        weight_class_label = tk.Label(edit_form_window, text="Weight Class", bg="#f0f0f0")
        weight_class_label.pack(pady=5)
        weight_class_var = tk.StringVar(edit_form_window)
        weight_class_var.set(competition_values[4])  # Prefill with existing weight class

        weight_class_dropdown = tk.OptionMenu(edit_form_window, weight_class_var, *weight_classes)
        weight_class_dropdown.pack(pady=5)
        # Function to save edits
        def save_edit_form():
            name = name_entry.get()
            date_str = date_entry.get()
            weight_class = weight_class_var.get()

            if update_competition(competition_id, name, date_str, weight_class):  # Pass weight_class to update_competition
                messagebox.showinfo("Success", "Competition updated successfully!")
                edit_form_window.destroy()
                update_competitions_table()
            else:
                messagebox.showerror("Error", "Failed to update competition.")

        save_button = tk.Button(edit_form_window, text="Save Changes", command=save_edit_form, bg="#FFA500", fg="white", font=("Arial", 10), padx=10, pady=5)
        save_button.pack(pady=20)


    # Edit competition button
    edit_competition_button = tk.Button(action_buttons_frame, text="Edit Competition", command=edit_selected_competition,
                                        bg="#FFA500", fg="white", relief="raised", font=("Arial", 10), padx=10, pady=5)
    edit_competition_button.grid(row=0, column=1, padx=10, pady=5)


    # Delete competition button
    def delete_selected_competition():
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a competition to delete.")
            return

        competition_id = treeview.item(selected_item, "values")[0]  # Get the competition ID
        result = messagebox.askyesno("Delete Confirmation", "Are you sure you want to delete this competition?")
        if result:
            delete_competition(competition_id)  # Call the delete competition function
            update_competitions_table()  # Update the table after deletion

    delete_competition_button = tk.Button(action_buttons_frame, text="Delete Competition", command=delete_selected_competition,
                                          bg="#FF6347", fg="white", relief="raised", font=("Arial", 10), padx=10, pady=5)
    delete_competition_button.grid(row=0, column=2, padx=10, pady=5)

    def manage_participants():
        # Get selected competition
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a competition to manage participants.")
            return

        competition_values = treeview.item(selected_item, "values")
        competition_id, competition_name = competition_values[0], competition_values[1]

        participants_window = tk.Toplevel(root)
        participants_window.title(f"Manage Participants for {competition_name}")
        participants_window.geometry("800x800")
        participants_window.configure(bg="#f0f0f0")

        tk.Label(participants_window, text=f"Participants in {competition_name}", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

        # Treeview for participants
        participant_columns = ("Athlete ID", "Name", "Weight", "Competition Category")
        participant_tree = ttk.Treeview(participants_window, columns=participant_columns, show="headings")
        participant_tree.pack(pady=10, fill="both", expand=True)

        for col in participant_columns:
            participant_tree.heading(col, text=col)
            participant_tree.column(col, anchor="center")

        def update_participants_table():
            for row in participant_tree.get_children():
                participant_tree.delete(row)
            participants = fetch_participants(competition_id)
            for participant in participants:
                participant_tree.insert("", "end", values=participant)

        update_participants_table()
    #ADD PARTICIPANT TO COMPE
        def add_participant_form():
            add_form = tk.Toplevel(participants_window)
            add_form.title("Add Participant")
            add_form.geometry("400x300")
            add_form.configure(bg="#f0f0f0")

            tk.Label(add_form, text="Add Participant", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)

            # Fetch all athletes to populate the dropdown
            athletes = fetch_all_athletes()

            # Prepare values for the dropdown in "Name - Category" format
            athlete_display = [f"{athlete[1]} - {athlete[2]}" for athlete in athletes]  # Assuming [1] is Name and [2] is Category

            # Create a Combobox to display athlete names with their categories
            tk.Label(add_form, text="Select Athlete", bg="#f0f0f0").pack(pady=5)
            athlete_combobox = ttk.Combobox(add_form, width=30, values=athlete_display)
            athlete_combobox.pack(pady=5)


            def save_participant():
                selected_display = athlete_combobox.get()
                if not selected_display:
                    messagebox.showwarning("Input Error", "Please select an athlete.")
                    return
                selected_athlete = next(
        (athlete for athlete in athletes if f"{athlete[1]} - {athlete[2]}" == selected_display),
                    None
                )

                if selected_athlete:
                    athlete_id = selected_athlete[0]
                    athlete_category = selected_athlete[2]  # Assuming the 3rd field is competition_category
                    competition_details = fetch_competition_details(competition_id)

                    if not competition_details:
                        messagebox.showerror("Error", "Competition details not found.")
                        return

                    competition_weight_class = competition_details.get("weight_class")

                    if athlete_category != competition_weight_class:
                        messagebox.showwarning(
                            "Mismatch",
                            "The athlete's competition category does not match the competition's weight class."
                        )
                        return

                    if add_participant(competition_id, athlete_id):
                        messagebox.showinfo("Success", "Participant added successfully!")
                        add_form.destroy()
                        update_participants_table()
                        update_competitions_table()
                    else:
                        messagebox.showerror("Error", "Failed to add participant.")
                else:
                    messagebox.showwarning("Error", "Athlete not found.")

            save_button = tk.Button(add_form, text="Save", command=save_participant, bg="#4CAF50", fg="white", padx=10, pady=5)
            save_button.pack(pady=20)

        #remove participant
        def remove_participant():
            selected_participant = participant_tree.selection()
            if not selected_participant:
                messagebox.showwarning("Selection Error", "Please select a participant to remove.")
                return

               # Get the selected row's data (athlete_id, Name, Weight, Competition Category)
            participant_values = participant_tree.item(selected_participant, "values")
            print(participant_values)  # Debugging to verify data

            # Ensure the selected row has enough values
            if len(participant_values) >= 1:  # At least athlete_id should be present
                athlete_id = participant_values[0]  # First column is athlete_id

                # Confirm removal
                confirm = messagebox.askyesno(
                    "Confirm Removal",
                    f"Are you sure you want to remove Athlete ID {athlete_id} from the competition?"
                )
                if confirm:
                    # Pass competition_id and athlete_id to the delete function
                    if delete_participant(competition_id, athlete_id):  # Use the stored `competition_id`
                        messagebox.showinfo("Success", "Participant removed successfully!")
                        update_participants_table()  # Update the participant table after removal
                        update_competitions_table()
                    else:
                        messagebox.showerror("Error", "Failed to remove participant.")
            else:
                messagebox.showerror("Data Error", "Participant data is incomplete.")

        action_frame = tk.Frame(participants_window, bg="#f0f0f0")
        action_frame.pack(pady=10)

        tk.Button(action_frame, text="Add Participant", command=add_participant_form, bg="#4CAF50", fg="white", padx=10, pady=5).grid(row=0, column=0, padx=10)
        tk.Button(action_frame, text="Remove Participant", command=remove_participant, bg="#FF6347", fg="white", padx=10, pady=5).grid(row=0, column=1, padx=10)
        
        action_buttons_frame = tk.Frame(manage_competitions_frame, bg="#f0f0f0")
        action_buttons_frame.pack(pady=10)
    tk.Button(action_buttons_frame, text="Manage Participants", command=manage_participants, bg="#00CED1", fg="white", padx=10, pady=5).grid(row=0, column=3, padx=10)
    # Treeview table to display competitions, participants count
    def update_competitions_table():
        # Clear the existing table
        for row in treeview.get_children():
            treeview.delete(row)

        # Fetch competitions with participants count from the database
        competitions = fetch_competitions()

        # Insert the competitions and participants count into the table
        for competition in competitions:
            competition_id, name, date, participant_count, weight_class = competition
            treeview.insert("", "end", values=(competition_id, name, date, participant_count, weight_class))

    # Create and pack Treeview widget for the competition table
    columns = ("Competition ID", "Competition Name", "Competition Date", "Participants Count", "Weight Class")
    treeview = ttk.Treeview(manage_competitions_frame, columns=columns, show="headings")
    treeview.pack(pady=20)

    # Define column headings
    for col in columns:
        treeview.heading(col, text=col)
        treeview.column(col, anchor="center")

    # Fetch and display competitions when the frame is loaded
    update_competitions_table()
    
    

    return manage_competitions_frame
