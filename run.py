import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")




cursor.execute("""
                SELECT * FROM suppliers
                """)

print(cursor.fetchall())

cursor.execute("""
                SELECT * FROM parts
                """)

print(cursor.fetchall())