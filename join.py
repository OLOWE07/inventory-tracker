import sqlite3
def list_parts():
        
    connection = sqlite3.connect("project1.db")
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")


    cursor.execute("""
                    SELECT suppliers.supplier_name, parts.part_name, parts.quantity
                    FROM parts
                    JOIN suppliers ON parts.supplier_ID = suppliers.supplier_ID
                    """)
    rows = cursor.fetchall()
    print(rows)

    for row in rows: 
        print("Mr/Mrs", row[0], "Supplied", row[1], "Quantity = ",row[2] )


    connection.close()
list_parts()
list_parts()