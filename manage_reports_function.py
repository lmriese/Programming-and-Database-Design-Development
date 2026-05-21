from db_conn import db_conn
from datetime import datetime
from calendar import monthrange
def fetch_all_athletes():
    # Create a cursor object using the db_conn (database connection)
    conn = db_conn()  # Database connection
    cursor = conn.cursor()
    # SQL query to fetch all athletes from the database
    query = "SELECT athlete_id, name FROM athletes"
    
    try:
        # Execute the query
        cursor.execute(query)
        
        # Fetch all the results
        athletes = cursor.fetchall()
        
        # Return the list of athletes
        return athletes
    
    except Exception as e:
        print("Error fetching athletes:", e)
        return []
    
    finally:
        # Close the cursor
        cursor.close()

from datetime import datetime

# Database connection function (replace with actual connection details)

def generate_invoice(athlete_id, invoice_month):
    conn = db_conn()
    cursor = conn.cursor()

    try:
        # Ensure invoice_month is in the correct date format (YYYY-MM-01)
        invoice_month_with_day = invoice_month + "-01"  # Ensure the day is 01
        invoice_date = datetime.strptime(invoice_month_with_day, "%Y-%m-%d")

        # Set the first day of the month for the start date
        start_date = invoice_date.replace(day=1)

        # Set the last day of the month for the end date
        last_day = monthrange(invoice_date.year, invoice_date.month)[1]
        end_date = invoice_date.replace(day=last_day)

        # Ensure the dates are in string format that SQL Server understands (YYYY-MM-DD)
        start_date_str = start_date.strftime('%Y-%m-%d')
        end_date_str = end_date.strftime('%Y-%m-%d')

        # Fetch athlete details: name, current weight, and weekly fee
        cursor.execute("""
            SELECT name, current_weight, weekly_fee
            FROM athletes
            WHERE athlete_id = ?
        """, (athlete_id,))
        athlete = cursor.fetchone()

        if not athlete:
            print("Error: Athlete not found.")
            return
        
        athlete_name, current_weight, weekly_fee = athlete
        
        # Calculate training fee: weekly_fee * 4 (assuming 4 weeks in a month)
        training_fee = weekly_fee * 4
        
        # Fetch the count of competitions the athlete participated in during the given month
        cursor.execute("""
            SELECT COUNT(*)
            FROM competition_participants cp
            JOIN competitions c ON cp.competition_id = c.competition_id
            WHERE cp.athlete_id = ?
            AND c.competition_date BETWEEN ? AND ?
        """, (athlete_id, start_date_str, end_date_str))
        
        competition_count_result = cursor.fetchone()
        competition_count = competition_count_result[0] if competition_count_result[0] else 0  # Default to 0 if no competitions

        # Calculate competition fee: 22 * competition_count
        competition_fee = competition_count * 22
        
        # Fetch coaching fees for the athlete in the given month
        cursor.execute("""
            SELECT SUM(coaching_fee) AS coaching_fee
            FROM private_coaching
            WHERE athlete_id = ?
            AND coaching_date BETWEEN ? AND ?
        """, (athlete_id, start_date_str, end_date_str))  # Use the string formatted dates
        
        coaching_fee_result = cursor.fetchone()
        coaching_fee = coaching_fee_result[0] if coaching_fee_result[0] else 0  # Default to 0 if no coaching fees

        # Calculate total fee: sum of training_fee, competition_fee, and coaching_fee
        total_fee = training_fee + competition_fee + coaching_fee
        
        # Insert the invoice data into the invoices table
        cursor.execute("""
            INSERT INTO invoices (athlete_id, invoice_month, training_fee, competition_fee, coaching_fee)
            VALUES (?, ?, ?, ?, ?)
        """, (athlete_id, invoice_month_with_day, training_fee, competition_fee, coaching_fee))
        
        conn.commit()  # Commit the transaction
        print(f"Invoice generated for {athlete_name} for {invoice_month}")
    
    except Exception as e:
        conn.rollback()  # Rollback in case of an error
        print(f"Error generating invoice: {e}")
    
    finally:
        cursor.close()  # Close the cursor
        conn.close()  # Close the connection

def generate_report(athlete_id, invoice_month):
    conn = db_conn()
    cursor = conn.cursor()

    try:
        # Fetch athlete's name and current weight
        cursor.execute("""
            SELECT name, current_weight
            FROM athletes
            WHERE athlete_id = ?
        """, (athlete_id,))
        athlete = cursor.fetchone()

        if not athlete:
            return "Athlete not found."

        name, current_weight = athlete

        # Fetch invoice details for the given month
        cursor.execute("""
            SELECT training_fee, competition_fee, coaching_fee, total_fee
            FROM invoices
            WHERE athlete_id = ? AND YEAR(invoice_month) = ? AND MONTH(invoice_month) = ?
        """, (athlete_id, int(invoice_month.split('-')[0]), int(invoice_month.split('-')[1])))
        invoice = cursor.fetchone()

        if not invoice:
            return f"No invoice found for Athlete ID {athlete_id} for {invoice_month}."

        training_fee, competition_fee, coaching_fee, total_fee = invoice

        # Fetch competition details for the given month
        cursor.execute("""
        SELECT c.competition_name, c.weight_class
        FROM competition_participants cp
        JOIN competitions c ON cp.competition_id = c.competition_id
        WHERE cp.athlete_id = ? AND YEAR(c.competition_date) = ? AND MONTH(c.competition_date) = ?
        """, (athlete_id, int(invoice_month.split('-')[0]), int(invoice_month.split('-')[1])))

        competitions = cursor.fetchall()
        if not competitions:
            print("Debug: No competitions found for athlete.")
        else:
            print(f"Debug: Competitions found - {competitions}")


        # Prepare the report
        report = f"Report for {name} (Athlete ID: {athlete_id}):\n\n"
        report += "Itemized Costs:\n"
        report += f" - Training Fee: ${training_fee:.2f}\n"
        report += f" - Competition Fee: ${competition_fee:.2f}\n"
        report += f" - Coaching Fee: ${coaching_fee:.2f}\n"
        report += f"Total Cost: ${total_fee:.2f}\n\n"

        # Compare weight categories
        report += "Weight Comparison with Competitions:\n"
        weight_mapping = {
                "Heavyweight": float("inf"),
                "Light-Heavyweight": 100.00,
                "Middleweight": 90.00,
                "Light-Middleweight": 81.00,
                "Lightweight": 73.00,
                "Flyweight": 66.00,
            }
        if competitions:
                for competition_name, weight_category in competitions:
                    if weight_category in weight_mapping:
                        competition_weight = weight_mapping[weight_category]
                        comparison = "above" if current_weight > competition_weight else "below"
                        report += f" - {competition_name}: Current weight ({current_weight}kg) is {comparison} the competition weight category ({competition_weight}kg).\n"
                    else:
                        report += f" - {competition_name}: Unable to compare weights (category: {weight_category}).\n"
        else:
                report += " - No competitions participated in this month.\n"

        return report

    except Exception as e:
        return f"Error generating report: {e}"

    finally:
        cursor.close()
        conn.close()
