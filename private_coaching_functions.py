from db_conn import db_conn
import pyodbc
import datetime

# Fetch all athletes from the database
def fetch_all_athletes():
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT athlete_id, name, competition_category FROM athletes")
    athletes = cursor.fetchall()
    conn.close()
    return athletes

# Fetch total coaching hours for an athlete in the current week
def fetch_weekly_coaching_hours(athlete_id, coaching_date):
    # Ensure the given coaching_date is a datetime object
    coaching_date = datetime.datetime.strptime(coaching_date, "%Y-%m-%d").date()

    # Find the start and end of the week based on the coaching date
    start_of_week = coaching_date - datetime.timedelta(days=coaching_date.weekday())  # Start of the week (Monday)
    end_of_week = start_of_week + datetime.timedelta(days=6)  # End of the week (Sunday)

    print(f"Start of week: {start_of_week}")
    print(f"End of week: {end_of_week}")
    
    conn = db_conn()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT SUM(hours) 
        FROM private_coaching
        WHERE athlete_id = ? AND coaching_date >= ? AND coaching_date <= ?
    """, (athlete_id, start_of_week, end_of_week))

    total_hours = cursor.fetchone()[0] or 0  # Default to 0 if no records are found
    conn.close()

    print(f"Total coaching hours for the week: {total_hours}")
    return total_hours



# Insert coaching hours into the private coaching table
def add_coaching_hours(athlete_id, additional_hours, coaching_fee, coaching_date):
    try:
        conn = db_conn()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO private_coaching (athlete_id, hours, coaching_fee, coaching_date) VALUES (?, ?, ?, ?)",
            (athlete_id, additional_hours, coaching_fee, coaching_date)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error adding coaching hours: {e}")
        return False
    
def fetch_coaching_records():
    try:
        # Create a database connection
        conn = db_conn()
        cursor = conn.cursor()

        # SQL query to fetch coaching records (joining private_coaching with athletes)
        cursor.execute("""
            SELECT pc.coaching_id, a.name, a.training_plan, a.competition_category, 
                   pc.hours, pc.coaching_fee, pc.coaching_date
            FROM private_coaching pc
            JOIN athletes a ON pc.athlete_id = a.athlete_id
        """)
        records = cursor.fetchall()

        # Close the connection
        cursor.close()
        conn.close()

        return records

    except pyodbc.Error as e:
        print("Error fetching coaching records:", e)
        return []

def update_coaching_hours(coaching_id, new_hours, new_fee):
    try:
        # Create a database connection
        conn = db_conn()
        cursor = conn.cursor()

        # SQL query to update coaching hours and fee for a given coaching_id
        cursor.execute("""
            UPDATE private_coaching
            SET hours = ?, coaching_fee = ?
            WHERE coaching_id = ?
        """, (new_hours, new_fee, coaching_id))

        # Commit the transaction
        conn.commit()

        # Check if the record was updated successfully
        if cursor.rowcount > 0:
            cursor.close()
            conn.close()
            return True
        else:
            cursor.close()
            conn.close()
            return False

    except pyodbc.Error as e:
        print("Error updating coaching hours:", e)
        return False

def delete_coaching_record(coaching_id):
    try:
        # Create a database connection
        conn = db_conn()
        cursor = conn.cursor()

        # SQL query to delete a coaching record by coaching_id
        cursor.execute("""
            DELETE FROM private_coaching
            WHERE coaching_id = ?
        """, (coaching_id,))

        # Commit the transaction
        conn.commit()

        # Check if the record was deleted successfully
        if cursor.rowcount > 0:
            cursor.close()
            conn.close()
            return True
        else:
            cursor.close()
            conn.close()
            return False

    except pyodbc.Error as e:
        print("Error deleting coaching record:", e)
        return False
