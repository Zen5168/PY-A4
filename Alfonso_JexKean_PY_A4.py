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
            # view_student_records()
            print("Viewing student records... (no functionality yet)")
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

# ADD STUDENT RECORD FUNCTION
def add_student_record():
  while True:
      try:
          name = input("Enter student name (or type DONE): ").upper()
          if name == "DONE":
                break
          
          if name == "":
                print("Name cannot be empty. Please try again.")
                continue
          
          grades = float(input("Enter student grades: "))

          with open("students.txt", "a") as file:
                file.write(f"{name}: {grades}\n")
                print("Student record added successfully!")
    
          while True:
            proceed = input("Do you want to add another? (y/n): ").lower().strip()
            if proceed in ['y', 'n', 'yes', 'no']:
               break
            print("Invalid input. Please type 'y' or 'n'.")

          if proceed in ['n', 'no']:
              break
      
      except ValueError:   
        print("Invalid input for grades. Please enter a numeric value.")
      
# MAIN FUNCTION
def main():
    menu()

if __name__ == "__main__":
    main()