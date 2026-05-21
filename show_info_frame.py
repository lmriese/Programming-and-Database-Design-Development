import tkinter as tk
from tkinter import ttk

def create_info_frame(root):
    # Create the main info frame
    info_frame = tk.Frame(root, bg="#000957", padx=20, pady=20)
    info_frame.place(x=0, y=180, relwidth=1, relheight=0.8)

    # Add title
    title_label = tk.Label(info_frame, text="Training Plans & Weight Categories", 
                           font=("Arial", 16, "bold"), bg="#000957", fg="white")
    title_label.pack(pady=10)

    # Create a container frame for the two columns
    content_frame = tk.Frame(info_frame, bg="#000957")
    content_frame.pack(fill="both", expand=True, pady=10)

    # Left column: Training Plan Details
    training_frame = tk.Frame(content_frame, bg="#000957", padx=20)
    training_frame.grid(row=0, column=0, sticky="nsew", padx=10)

    training_plan_label = tk.Label(training_frame, text="Training Plan – Prices (EGBP):", 
                                   font=("Arial", 14), bg="#000957", fg="white")
    training_plan_label.pack(anchor="w", pady=5)

    training_plans = [
        "Beginner (2 sessions per week) – weekly fee: £25.00",
        "Intermediate (3 sessions per week) – weekly fee: £30.00",
        "Elite (5 sessions per week) – weekly fee: £35.00",
        "Private tuition – per hour: £9.50",
        "Competition entry fee – per competition: £22.00"
    ]

    for plan in training_plans:
        tk.Label(training_frame, text=plan, font=("Arial", 12), bg="#000957", fg="white").pack(anchor="w")

    # Right column: Weight Categories
    weight_frame = tk.Frame(content_frame, bg="#000957", padx=20)
    weight_frame.grid(row=0, column=1, sticky="nsew", padx=10)

    categories_label = tk.Label(weight_frame, text="Weight Categories:", 
                                font=("Arial", 14), bg="#000957", fg="white")
    categories_label.pack(anchor="w", pady=5)

    categories = [
        ("Heavyweight", "Unlimited (Over 100)"),
        ("Light-Heavyweight", "100"),
        ("Middleweight", "90"),
        ("Light-Middleweight", "81"),
        ("Lightweight", "73"),
        ("Flyweight", "66"),
    ]

    # Create a table-like display for weight categories
    table_frame = tk.Frame(weight_frame, bg="#000957")
    table_frame.pack(fill="x", pady=10)

    tk.Label(table_frame, text="Category", font=("Arial", 12, "bold"), bg="#000957", fg="white").grid(row=0, column=0, padx=10, pady=5)
    tk.Label(table_frame, text="Upper Weight Limit (kg)", font=("Arial", 12, "bold"), bg="#000957", fg="white").grid(row=0, column=1, padx=10, pady=5)

    for i, (category, limit) in enumerate(categories, start=1):
        tk.Label(table_frame, text=category, font=("Arial", 12), bg="#000957", fg="white").grid(row=i, column=0, padx=10, pady=5, sticky="w")
        tk.Label(table_frame, text=limit, font=("Arial", 12), bg="#000957", fg="white").grid(row=i, column=1, padx=10, pady=5, sticky="w")

    # Configure columns to expand evenly
    content_frame.grid_columnconfigure(0, weight=1)
    content_frame.grid_columnconfigure(1, weight=1)

    return info_frame


