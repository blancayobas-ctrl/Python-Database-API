# ====================================== #
# Connecting to MySQL & creating new DB  #
# ======================================
import mysql.connector 
from mysql.connector import Error 

connection = None

try:
    # Connecting to MySQL before creating the new DB 
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Animo1984$'
    )

    if connection.is_connected():
        cursor = connection.cursor()

        # Creating the new DB, After establishing a connection to MySQL
        db_name= "RegistrationDB"
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")

        print(f"Database '{db_name} created successfully")

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if connection is not None and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")

