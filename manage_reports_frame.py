import tkinter as tk
from tkinter import ttk, messagebox, simpledialog  
from db_conn import db_conn
from manage_reports_function import fetch_all_athletes, generate_invoice, generate_report  # Import generate_invoice function

# Function to create the reports frame
def create_reports_frame(root):
    # Create the frame for reports with styling
    manage_reports_frame = tk.Frame(root, bg="#f0f0f0", padx=20, pady=20)
    manage_reports_frame.pack(padx=20, pady=20)

    # Title Label for Reports Section
    title_label = tk.Label(manage_reports_frame, text="Athlete Reports", font=("Helvetica", 16, "bold"), bg="#f0f0f0")
    title_label.grid(row=0, column=0, columnspan=2, pady=10)

    # Fetch all athletes using the function
    athletes = fetch_all_athletes()

    # Create the table (Treeview) for displaying athlete IDs and names
    treeview = ttk.Treeview(manage_reports_frame, columns=("Athlete ID", "Athlete Name"), show="headings")

    # Configure the columns
    treeview.heading("Athlete ID", text="Athlete ID")
    treeview.heading("Athlete Name", text="Athlete Name")

    # Center the text in the columns
    treeview.column("Athlete ID", anchor="center")
    treeview.column("Athlete Name", anchor="center")

    # Insert the data into the treeview
    for athlete in athletes:
        athlete_id, athlete_name = athlete  # Assuming athlete is a tuple like (id, name)
        treeview.insert("", "end", values=(athlete_id, athlete_name))

    # Make the table fill the width of the frame and center it
    treeview.grid(row=2, column=0, columnspan=2, pady=10, sticky="nsew")

    # Make the columns adjustable and center the content
    manage_reports_frame.grid_rowconfigure(2, weight=1)  # Allow the table to expand vertically
    manage_reports_frame.grid_columnconfigure(0, weight=1)  # Allow the table to expand horizontally
    manage_reports_frame.grid_columnconfigure(1, weight=1)  # Allow the table to expand horizontally

    # Add the button to generate an invoice for the selected athlete
    def generate_invoice_for_selected_athlete():
        selected_item = treeview.selection()  # Get the selected row
        if selected_item:
            athlete_id = treeview.item(selected_item[0], 'values')[0]  # Get the athlete ID from the selected row
            invoice_month = tk.simpledialog.askstring("Input", "Enter the invoice month (YYYY-MM):")  # Prompt for month
            if invoice_month:
                try:
                    # Call the generate_invoice function
                    generate_invoice(int(athlete_id), invoice_month)
                    messagebox.showinfo("Success", f"Invoice generated for Athlete ID {athlete_id} for {invoice_month}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to generate invoice: {e}")
        else:
            messagebox.showwarning("Selection Error", "Please select an athlete from the list.")

    # Add the "Generate Invoice" button
    generate_invoice_button = tk.Button(
        manage_reports_frame,
        text="Generate Invoice",
        font=("Helvetica", 12),
        bg="#FF5722",
        fg="white",
        relief="flat",
        width=20,
        command=generate_invoice_for_selected_athlete  # Trigger the invoice generation
    )
    generate_invoice_button.grid(row=3, column=0, columnspan=2, pady=10)

    # Add the button to generate an athlete report
    def generate_athlete_report():
        selected_item = treeview.selection()  # Get the selected row from the table
        if selected_item:
            athlete_id = treeview.item(selected_item[0], 'values')[0]  # Get the athlete ID from the selected row
            invoice_month = tk.simpledialog.askstring("Input", "Enter the invoice month (YYYY-MM):")  # Prompt for the invoice month
            if invoice_month:
                try:
                    # Call the generate_report function with both arguments
                    report_content = generate_report(int(athlete_id), invoice_month)
                    # Display the generated report in a messagebox
                    messagebox.showinfo("Athlete Report", report_content)
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to generate report: {e}")
            else:
                messagebox.showwarning("Input Error", "Please enter a valid month.")
        else:
            messagebox.showwarning("Selection Error", "Please select an athlete from the list.")

    # Add the "Generate Athlete Report" button
    generate_report_button = tk.Button(
        manage_reports_frame,
        text="Generate Athlete Report",
        font=("Helvetica", 12),
        bg="#4CAF50",
        fg="white",
        relief="flat",
        width=20,
        command=generate_athlete_report  # Trigger the report generation
    )
    generate_report_button.grid(row=4, column=0, columnspan=2, pady=20)

    return manage_reports_frame
