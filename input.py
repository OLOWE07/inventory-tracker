try:
    part_id = int(input("Choose a part ID: "))
    quantity = int(input("Choose a quantity: "))

    print("Part", part_id, "will get quantity", quantity )
except ValueError:
    print("Please type numbers only")
    print("Please type numbers only")