
import os

class FileHandler:

    def choose_file(self):
        self.filename = input("Enter file name or path: ")

    def read_file(self):
        try:
            with open(self.filename, "r") as file:
                print("\nFile Content:")
                print(file.read())

        except FileNotFoundError:
            print("File not found!")

    def write_file(self):
        data = input("Enter content to write: ")

        with open(self.filename, "w") as file:
            file.write(data)

        print("Content written successfully!")

    def append_file(self):
        data = input("Enter content to append: ")

        with open(self.filename, "a") as file:
            file.write(" " + data)

        print("Content appended successfully!")

    def delete_file(self):
        if os.path.exists(self.filename):
            confirm = input("Are you sure? (yes/no): ")

            if confirm.lower() == "yes":
                os.remove(self.filename)
                print("File deleted successfully!")
            else:
                print("Deletion cancelled.")
        else:
            print("File not found!")

    def menu(self):
        while True:
            print("\n1. Choose File")
            print("2. Read File")
            print("3. Write File")
            print("4. Append File")
            print("5. Delete File")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.choose_file()

            elif choice == "2":
                self.read_file()

            elif choice == "3":
                self.write_file()

            elif choice == "4":
                self.append_file()

            elif choice == "5":
                self.delete_file()

            elif choice == "6":
                print("Thank you!")
                break

            else:
                print("Invalid choice!")


obj = FileHandler()
obj.menu()