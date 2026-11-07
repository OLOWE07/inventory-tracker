import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute(
    "INSERT INTO parts (part_name, quantity, supplier_ID) VALUES (?, ?, ?)",
    ("test", 1, 1)
)

print("New part_ID:", cursor.lastrowid)

connection.commit()
connection.close()