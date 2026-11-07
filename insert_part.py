import sqlite3

def add_part(part_name, quantity, supplier_ID):
        
    connection = sqlite3.connect("project1.db")
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("""
                    INSERT INTO parts (part_name, quantity, supplier_ID) 
                    VALUES (?, ?, ?)
                    """,
                    (part_name, quantity, supplier_ID)
                )


    connection.commit()
    connection.close()
# add_part("Wires", 15, 4)