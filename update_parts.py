import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("UPDATE parts SET quantity = ? WHERE part_ID = ?",
                (10, 3)
                )

connection.commit()
connection.close()