import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.executemany("""
                INSERT INTO suppliers (supplier_name, supplier_phone) VALUES (?, ?)
                """,
                [
                ("Faith", "09099988877"),
                ("Jude", "08077777776"),
                ("Peter", "07023458599")
                ]
                )


connection.commit()
connection.close()