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
           # add_student_record()
           print("Adding student record... (no functionality yet)")
        elif choice == '2':
            # view_student_records()
            print("Viewing student records... (no functionality yet)")
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

def main():
    menu()

if __name__ == "__main__":
    main()