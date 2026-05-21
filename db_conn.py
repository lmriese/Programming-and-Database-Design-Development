import pyodbc

def db_conn():
    try:
        connection = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};" #Palitan mo kung ano man driver mo
        "SERVER=localhost\MSSQLSERVER11;" #Palitan mo kung ano man server mo
        "DATABASE=nsj_db;"
        "Trusted_Connection=yes;"
    )
        print("Database connection successful!")
        return connection
    except pyodbc.Error as err:
        print(f"Error: {err}")
        return None
