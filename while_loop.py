
while True:
    choice = input("Enter your choice: ")
    try:    
        if choice == "1":
            part_id = int(input("Choose a part ID: "))
            print("part_ID is ", part_id)
        elif choice == "2":
            quantity = int(input("Choose a quantity: "))
            print("quantity is ", quantity)
        elif choice == "q":
            print("Quitting!, Goodbye")
            break
        else:
            print("choose 1,2 or q")
    except ValueError:
        print("Please type numbers only")     
        
