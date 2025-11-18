import mysql.connector

try:
    # Create connection
    connection = mysql.connector.connect(
        host="localhost",      # your host (127.0.0.1)
        user="root",           # your MySQL username
        password="your_password",  # your MySQL password
        database="testdb"      # your database name
    )

    if connection.is_connected():
        print("Connected to MySQL database!")

    # Create a cursor
    cursor = connection.cursor()

    # Execute a query
    cursor.execute("SELECT DATABASE();")
    record = cursor.fetchone()
    print("You're connected to:", record)

except mysql.connector.Error as e:
    print("Error:", e)

finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed.")