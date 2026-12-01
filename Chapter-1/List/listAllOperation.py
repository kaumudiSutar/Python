my_list = [10, 20, 30, 40, 50]

while True:
    print("\n--- LIST OPERATIONS ---")
    print("1. Display List")
    print("2. Add Element")
    print("3. Insert Element at Index")
    print("4.Sort List")
    print("5.Reverse List")
    print("6. Find Length")      
    print("7. Clear List")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice (1-8): "))
    except ValueError:
        print("Invalid input! Please enter a number from 1 to 8.")
        continue

    if choice == 1:
        print("List:  ", my_list)

    elif choice == 2:
        try:
            value = int(input("Enter integer element to add: "))
            my_list.append(value)
            print("Updated List:", my_list)
        except ValueError:
            print("Please enter a valid integer.")

    elif choice == 3:
        try:
            index = int(input("Enter index: "))
            value = int(input("Enter element: "))

            if 0 <= index <= len(my_list):
                my_list.insert(index, value)
                print("Updated List:", my_list)
            else:
                print("Invalid index!")
        except ValueError:
            print("Please enter valid integers.")

    elif choice == 4:
        my_list.sort()
        print("Sorted List:", my_list)

    elif choice == 5:
        my_list.reverse()
        print("Reversed List:", my_list)

    elif choice == 6:
        print("Length of List:", len(my_list))

    elif choice == 7:
        my_list.clear()
        print("List cleared:", my_list)

    elif choice == 8:
        print("Program ended.")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 13.")