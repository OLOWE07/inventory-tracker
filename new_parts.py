import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.executemany("""
                INSERT INTO parts (part_name, quantity, supplier_ID) 
                VALUES (?, ?, ?)
                """,
                [
                ("PCBs", 10, 2),
                ("Arduino", 15, 3),
                ("Sensors", 23, 4)
                ]
               )

connection.commit()
connection.close()