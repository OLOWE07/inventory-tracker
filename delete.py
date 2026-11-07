import sqlite3

def delete_part(part_id):

    connection = sqlite3.connect("project1.db")
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

     

    cursor.execute("SELECT * FROM parts WHERE part_ID = ?", (part_id,))
    print("About to delete:", cursor.fetchall())

    cursor.execute("DELETE FROM parts WHERE part_ID = ?", (part_id,))

    connection.commit()
    connection.close()
delete_part(5)