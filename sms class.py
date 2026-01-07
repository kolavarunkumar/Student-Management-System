import os

class Student:
    def __init__(self, sid, name, dept):
        self.sid = sid
        self.name = name
        self.dept = dept

    def __str__(self):
        return f"ID: {self.sid} | Name: {self.name} | Dept: {self.dept}"

class StudentManagementSystem:
    def __init__(self, filename="students.txt"):
        self.filename = filename
        self.students = self.load_from_file()

    def load_from_file(self):
        loaded_students = []
        if not os.path.exists(self.filename):
            return loaded_students

        with open(self.filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    student_obj = Student(parts[0], parts[1], parts[2])
                    loaded_students.append(student_obj)
        return loaded_students

    def save_to_file(self):
        with open(self.filename, "w") as file:
            for s in self.students:
                file.write(f"{s.sid},{s.name},{s.dept}\n")

    def add(self):
        sid = input("Enter student ID: ")
        name = input("Enter student Name: ")
        dept = input("Enter student Department: ")
        
        new_student = Student(sid, name, dept)
        self.students.append(new_student)
        
        self.save_to_file()
        print("Details added and saved successfully!")

    # --- NEW DELETE METHOD ---
    def delete(self):
        sid = input("Enter student ID to delete: ")
        original_count = len(self.students)
        
        # Keep only the students whose ID does NOT match the one to delete
        self.students = [s for s in self.students if s.sid != sid]
        
        if len(self.students) < original_count:
            self.save_to_file()  # Update the text file
            print(f"Student with ID {sid} deleted successfully.")
        else:
            print("Student ID not found.")

    def display(self):
        if not self.students:
            print("No students found.")
            return
        
        print("\n--- Student Records ---")
        for s in self.students:
            print(s)

    def search(self):
        sid = input("Enter student ID to search: ")
        for s in self.students:
            if s.sid == sid:
                print(f"Found: {s}")
                return
        print("Student not found.")

# --- MAIN PROGRAM EXECUTION ---
def main():
    sms = StudentManagementSystem()

    while True: 
        print("\n**** Welcome to SMS (OOP) ****")
        print("1. Add Student\n2. View Students\n3. Search Student\n4. Delete Student\n5. EXIT")
        
        choice = input("Enter choice (1-5): ")

        if choice == "1":
            sms.add()
        elif choice == "2":
            sms.display()
        elif choice == "3":
            sms.search()
        elif choice == "4":
            sms.delete()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()