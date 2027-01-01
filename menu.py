import sqlite3

DB_NAME = "project1.db"

def list_parts():
        
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")


    cursor.execute("""
                    SELECT parts.part_ID, suppliers.supplier_name, parts.part_name, parts.quantity
                    FROM parts
                    JOIN suppliers ON parts.supplier_ID = suppliers.supplier_ID
                    """)
    rows = cursor.fetchall()
    
    # print(rows)

    # for row in rows: 
    #     print("Mr/Mrs", row[0], "Supplied", row[1], "Quantity = ",row[2] )

    
    connection.close()
    return rows
def get_parts(part_id): 
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
   
    cursor.execute("PRAGMA foreign_keys = ON;")
   
   
    cursor.execute("""
                       SELECT suppliers.supplier_name, parts.part_name, parts.quantity
                       FROM parts 
                       JOIN suppliers ON parts.supplier_ID = suppliers.supplier_ID
                       WHERE part_id = ?
                       """,
                      (part_id,)
                      )
       
    rows = cursor.fetchall() 
    connection.close()
    
    return rows

def update_quantity(part_ID, new_quantity):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("UPDATE parts SET quantity = ? WHERE part_ID = ?",
                    (new_quantity, part_ID)
                    )

    if cursor.rowcount == 0:
        print("No part with ID", part_ID)
    else:
        print("Updated part", part_ID)


    connection.commit()
   


    connection.close()
def low_stock(limit):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
                    SELECT part_ID, quantity, part_name FROM parts WHERE quantity <= ?
                    """,
                    (limit, ))
    
   
    lim = cursor.fetchall()
    connection.close()
    return lim 
    

def add_part(part_name, quantity, supplier_ID):
        
    connection = sqlite3.connect(DB_NAME)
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

def delete_part(part_id):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("PRAGMA foreign_keys = ON;")

    cursor.execute("SELECT * FROM parts WHERE part_ID = ?", (part_id,))
    print("About to delete:", cursor.fetchall())

    cursor.execute("DELETE FROM parts WHERE part_ID = ?", (part_id,))

    if cursor.rowcount == 0:
        print("No part with ID", part_id)
    else:
        print("Deleted part", part_id)

    connection.commit()
    connection.close()

def main():
    while True:
        print("Enter 1 to list_parts")
        print("Enter 2 look up a part by ID" )
        print("Enter 3 to find parts at or below a quantity")
        print("Enter 4 to update quantity")
        print("Enter 5 to add a new part")
        print("Enter 6 to delete a part")
        print("Enter q to quit the program")
        choice = input("Enter your choice: ")
        try:  
            if choice == "1":
                #list_parts()
                rows = list_parts()
                for row in rows:
                    print("part_id ", row[0], "Mr/Mrs", row[1], "Supplied", row[2], "Quantity = ", row[3])
            elif choice == "2":
                part_id = int(input("Choose a part ID: "))
                rows = get_parts(part_id)
                if rows:
                    print(rows)
                else:
                    print("No information available.")
            elif choice == "3":
                quantity = int(input("Choose a quantity: "))
                low_stock = low_stock(quantity)
                
                if low_stock:
                    print(low_stock)
                else:
                    print("No available information .")
            elif choice == "4":
                part_id = int(input("Enter the part_ID: "))
                new_quantity = int(input("Enter the new quantity: "))
                update_quantity(part_id, new_quantity)
                #print("New quantity = ", new_quantity ,"For Part with ID number ", part_id)
            elif choice == "5": 
                part_name = input("Enter you part name: ")
                quantity = int(input("Enter the quantity: "))
                supplier_ID = int(input("Enter the suppliers ID: "))
                add_part(part_name, quantity, supplier_ID)
                print("New part added!")
            elif choice == "6":
                part_id = int(input("Enter the part_id: "))
                delete_part(part_id)

            elif choice == "q":
                print("Quitting!, Goodbye")
                break
            else:
                print("choose 1,2,3,4,5,6 or q")
        except ValueError:
            print("Please type numbers only") 
        except sqlite3.IntegrityError:
            print("The database refused that value")    
            
if __name__ == "__main__":
    main()