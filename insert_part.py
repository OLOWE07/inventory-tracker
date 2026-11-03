import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
                INSERT INTO parts (part_name, quantity, supplier_ID) 
                VALUES (?, ?, ?)
                """,
                ("Servo_motors", 20, 1)
               )


connection.commit()
connection.close()