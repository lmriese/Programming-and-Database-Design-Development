import calendar
from datetime import datetime, timedelta
from tkinter import messagebox
from db_conn import db_conn
import pyodbc

# Function to calculate second Saturday of the month
def get_second_saturday(year, month):
    first_day_of_month = datetime(year, month, 1)
    first_saturday = first_day_of_month + timedelta(days=(5 - first_day_of_month.weekday()) % 7)
    second_saturday = first_saturday + timedelta(weeks=1)
    return second_saturday.date()

# Function to save competition
def save_competition(name, date_str, weight_class, root):
    try:
        conn = db_conn()  # Get the database connection
        cursor = conn.cursor()

        # SQL query to insert competition data with weight class
        query = """
        INSERT INTO competitions (competition_name, competition_date, weight_class)
        VALUES (?, ?, ?);
        """
        
        cursor.execute(query, (name, date_str, weight_class))  # Execute query with competition details
        conn.commit()  # Commit changes to the database
        conn.close()
        
        print("Competition saved successfully!")
        
    except pyodbc.Error as e:
        print("Error saving competition:", e)

# Fetch competitions with participants count
def fetch_competitions():
    try:
        # Establish database connection
        conn = db_conn()  # Get connection using your db_conn function
        cursor = conn.cursor()

        # SQL query to fetch competition data along with the count of participants
        cursor.execute("""
            SELECT 
                c.competition_id, 
                c.competition_name, 
                c.competition_date, 
                COUNT(cp.participation_id) AS participants_count,
                c.weight_class
            FROM 
                competitions c
            LEFT JOIN 
                competition_participants cp ON c.competition_id = cp.competition_id
            GROUP BY 
                c.competition_id, c.competition_name, c.competition_date, c.weight_class;
        """)

        # Fetch all results
        competitions = cursor.fetchall()
        return competitions

    except pyodbc.Error as e:
        print(f"Database error: {e}")
        return []

    except Exception as e:
        print(f"Error fetching competitions: {e}")
        return []

    finally:
        # Ensure resources are closed properly
        if cursor:
            cursor.close()
        if conn:
            conn.close()

# Delete competition
def delete_competition(competition_id):
    try:
        conn = db_conn()
        cursor = conn.cursor()
        
        # Delete participants associated with the competition
        cursor.execute("DELETE FROM competition_participants WHERE competition_id = ?", (competition_id,))
        
        # Delete the competition itself
        cursor.execute("DELETE FROM competitions WHERE competition_id = ?", (competition_id,))
        
        conn.commit()  # Commit the changes
        conn.close()  # Close the connection
        
        messagebox.showinfo("Success", "Competition deleted successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while deleting the competition: {e}")

# Update competition
# Update competition
def update_competition(competition_id, name, date_str, weight_class):
    try:
        competition_date = datetime.strptime(date_str, "%Y-%m-%d")
        conn = db_conn()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE competitions
            SET competition_name = ?, competition_date = ?, weight_class = ?
            WHERE competition_id = ?
        """, (name, competition_date, weight_class, competition_id))

        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error updating competition: {e}")
        return False

# Add participant
def add_participant(competition_id, athlete_id):
    try:
        if not athlete_id:
            raise ValueError("Participant id cannot be empty.")

        conn = db_conn()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO competition_participants (competition_id, athlete_id) VALUES (?, ?)", (competition_id, athlete_id))
        conn.commit()
        cursor.close()
        conn.close()
        return True
    except Exception as e:
        print(f"Error adding participant: {e}")
        return False

def delete_participant(competition_id, athlete_id):
    try:
        conn = db_conn()  # Database connection
        cursor = conn.cursor()

        # Execute the delete query
        cursor.execute(
            "DELETE FROM competition_participants WHERE competition_id = ? AND athlete_id = ?;",
            (competition_id, athlete_id)
        )
        conn.commit()
        return cursor.rowcount > 0  # Returns True if a row was deleted

    except Exception as e:
        print(f"Error removing participant: {e}")
        return False

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()




def fetch_participants(competition_id):
    try:
        # Establish database connection
        conn = db_conn()  # Call the function to get a connection object
        cursor = conn.cursor()
        
        # SQL query to fetch participants
        query = """
        SELECT 
            a.athlete_id,
            a.name,
            a.current_weight,
            a.competition_category
        FROM 
            competition_participants cp
        JOIN 
            athletes a ON cp.athlete_id = a.athlete_id
        WHERE 
            cp.competition_id = ?;
        """
        
        # Execute the query
        cursor.execute(query, (competition_id,))
        
        # Fetch results
        participants = cursor.fetchall()
        
        # Format results into a list of tuples for Treeview
        formatted_participants = [(row.athlete_id, row.name, row.current_weight, row.competition_category) for row in participants]
        
        # Close the connection
        conn.close()
        
        return formatted_participants
    
    except pyodbc.Error as e:
        print("Error fetching participants:", e)
        return []
    

def fetch_competition_details(competition_id):
    try:
        conn = db_conn()
        cursor = conn.cursor()

        # Query to fetch competition details for a specific competition ID
        cursor.execute("""
            SELECT competition_id, competition_name, competition_date, weight_class
            FROM competitions
            WHERE competition_id = ?
        """, (competition_id,))

        row = cursor.fetchone()
        if row:
            return {
                "competition_id": row[0],
                "competition_name": row[1],
                "competition_date": row[2],
                "weight_class": row[3]
            }
        return None

    except Exception as e:
        print(f"Error fetching competition details: {e}")
        return None

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def fetch_all_athletes():
    # This function fetches athletes with Intermediate or Elite training plans
    try:
        conn = db_conn()  # Get the database connection
        cursor = conn.cursor()

        # SQL query to fetch athletes with Intermediate or Elite training plans
        query = """
        SELECT athlete_id, name, competition_category
        FROM athletes
        WHERE training_plan IN ('Intermediate', 'Elite');
        """
        cursor.execute(query)

        # Fetch all athlete data
        athletes = cursor.fetchall()

        # Close the connection
        conn.close()

        # Return the athletes as a list of tuples (athlete_id, name)
        return [(athlete.athlete_id, athlete.name, athlete.competition_category) for athlete in athletes]

    except pyodbc.Error as e:
        print("Error fetching athletes:", e)
        return []
