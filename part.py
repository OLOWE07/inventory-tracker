import sqlite3

connection = sqlite3.connect("project1.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute ("""
                CREATE TABLE IF NOT EXISTS parts(
                part_ID INTEGER PRIMARY KEY,
                part_name TEXT NOT NULL,
                quantity INTEGER CHECK(quantity >= 0),
                supplier_ID  INTEGER NOT NULL,
                FOREIGN KEY (supplier_ID) REFERENCES suppliers(supplier_ID)
                );
                """)



connection.commit()
connection.close()


