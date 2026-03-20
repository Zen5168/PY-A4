import os

# MENU FUNCTION
def menu():
    while True:
        print("\nMenu:")
        print("""
1. Add Student Record   
2. View Student Records
3. Exit
              """)
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
           add_student_record()
        elif choice == '2':
            view_student_records()
        elif choice == '3':
            print()
            print("Exiting the program... Sayonara ~")
            print()
            break
        else:
            print("Invalid choice. Please try again.")

# ADD STUDENT RECORD FUNCTION
def add_student_record():
    while True:
        try:
            print()
            name = input("Enter student name (or type DONE): ").strip().upper()
            
            if name == "DONE":
                break
            if name == "":
                print("Name cannot be empty. Please try again.")
                continue

            # DUPLICATE STUDENT CHECKER
            is_duplicate = False
            with open("students.txt", "r") as file:
                for line in file:
                    if line.upper().startswith(f"{name}:"):
                        is_duplicate = True
                        break
            
            if is_duplicate:
                print()
                print(f"Error: A record for '{name}' already exists!")
                continue 

            print()
            grades = float(input("Enter student grades (0-100): "))
            if grades < 0 or grades > 100:
                print("Error: Grade must be between 0 and 100. Please try again.")
                continue

            with open("students.txt", "a") as file:
                file.write(f"{name}: {grades}\n")
                print("\nStudent record added successfully!")
    
            while True:
                print()
                proceed = input("Do you want to add another? (y/n): ").lower().strip()
                if proceed in ['y', 'n', 'yes', 'no']:
                    break
                print("\nInvalid input. Please type 'y' or 'n'.")

            if proceed in ['n', 'no']:
                break
      
        except ValueError:   
            print("\nInvalid input for grades. Please enter a numeric value.")
      

# VIEW STUDENT RECORDS FUNCTION
def view_student_records():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()
            if not records:
                print("No student records found.")
                return
            
            print()
            print("\nStudent Records:")
            print("----------------")
            for record in records:
                print(record.strip())
            print("----------------")

    except FileNotFoundError:
        print("No student records found. The file does not exist.")

# CHECK FILE EXISTENCE FUNCTION
def check_file_existence():
    if not os.path.exists("students.txt"):
        print()
        print("Student file does not exist. Creating \"students.txt\" file...")
        with open("students.txt", "w") as file:
            pass
        print("\"students.txt\" file created successfully!")

# MAIN FUNCTION
def main():
    check_file_existence()
    menu()

if __name__ == "__main__":
    main()