import sqlite3
def update_quantity(part_ID, new_quantity):
    connection = sqlite3.connect("project1.db")
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("UPDATE parts SET quantity = ? WHERE part_ID = ?",
                    (new_quantity, part_ID)
                    )

    connection.commit()
    connection.close()

update_quantity(2, 10)