import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute ("""
                CREATE TABLE IF NOT EXISTS suppliers(
                supplier_ID INTEGER PRIMARY KEY,
                supplier_name TEXT NOT NULL,
                supplier_phone TEXT
                );
                """)


connection.commit()
connection.close()