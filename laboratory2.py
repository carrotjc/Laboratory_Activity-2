class Student:
    
    def __init__(self, name):
        self.name = name
        self.grades = []
    
    def add_grade(self, grade):
        try:
            grade_value = float(grade)
            if grade_value < 0 or grade_value > 100:
                print("Error: Grade must be between 0 and 100.")
                return False
            self.grades.append(grade_value)
            print(f"Grade {grade_value} added successfully.")
            return True
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")
            return False
    
    def calculate_average(self):
        try:
            if len(self.grades) == 0:
                print("Error: No grades available to calculate average.")
                return None
            average = sum(self.grades) / len(self.grades)
            return round(average, 2)
        except Exception as e:
            print(f"Error calculating average: {e}")
            return None
    
    def display_info(self):
        print("\n" + "="*40)
        print(f"Student Name: {self.name}")
        print(f"Grades: {self.grades if self.grades else 'No grades yet'}")
        
        average = self.calculate_average()
        if average is not None:
            print(f"Average Grade: {average}")
        print("="*40 + "\n")


def main():
    print("Welcome to Student Grade Management System!\n")
    
    try:
        student_name = input("Enter student name: ").strip()
        if not student_name:
            print("Error: Name cannot be empty.")
            return
        
        student = Student(student_name)
        
        while True:
            print("\nMenu:")
            print("1. Add a grade")
            print("2. View student info")
            print("3. Exit")
            
            try:
                choice = input("Enter your choice (1/2/3): ").strip()
                
                if choice == "1":
                    grade = input("Enter grade: ").strip()
                    student.add_grade(grade)
                
                elif choice == "2":
                    student.display_info()
                
                elif choice == "3":
                    print("Thank you for using the system. Goodbye!")
                    break
                
                else:
                    print("Error: Invalid choice. Please enter 1, 2, or 3.")
            
            except KeyboardInterrupt:
                print("\n\nProgram interrupted by user.")
                break
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()