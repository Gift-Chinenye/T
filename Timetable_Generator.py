class TimetableSystem:
    def __init__(self):
        # List of all unique courses added to the system
        self.courses = []
        
        # Dictionary tracking students and their registered courses
        # Format: {"Student Name": ["COURSE1", "COURSE2"]}
        self.students = {}
        
        # Hardcoded available timeline slots
        self.slots = [
            "Monday Morning",
            "Monday Afternoon",
            "Tuesday Morning",
            "Tuesday Afternoon"
        ]
        
        # The finalized timetable mapping: {"Slot Name": ["COURSE1", "COURSE2"]}
        self.timetable = {slot: [] for slot in self.slots}

    def add_course(self):
        print("\n--- 📖 Add New Course ---")
        course_code = input("Enter course code (e.g., MTH101): ").strip().upper()
        
        if not course_code:
            print("❌ Course code cannot be empty.")
            return
            
        if course_code in self.courses:
            print(f"⚠️ {course_code} already exists in the system.")
        else:
            self.courses.append(course_code)
            print(f"✅ Course {course_code} added successfully!")

    def register_student(self):
        print("\n--- 👤 Register Student ---")
        if not self.courses:
            print("❌ Add courses to the system before registering students.")
            return
            
        name = input("Enter student name: ").strip()
        if not name:
            print("❌ Name cannot be empty.")
            return

        print(f"\nAvailable Courses: {', '.join(self.courses)}")
        selected_courses = input("Enter courses separated by commas (e.g., MTH101, PHY101): ").strip().upper()
        
        # Parse inputs, stripping blank spaces
        student_courses = [c.strip() for c in selected_courses.split(",") if c.strip()]
        
        # Validate that all inputted courses actually exist
        valid_courses = []
        for course in student_courses:
            if course in self.courses:
                valid_courses.append(course)
            else:
                print(f"⚠️ Warning: '{course}' does not exist and was skipped.")

        if not valid_courses:
            print("❌ Registration aborted. No valid courses were selected.")
            return

        self.students[name] = valid_courses
        print(f"✅ Registered {name} for: {', '.join(valid_courses)}")

    def get_conflicts(self):
        """
        Discovers pairs of courses that share at least one student.
        Returns a set of tuples containing conflicting pairs.
        """
        conflicts = set()
        for course_list in self.students.values():
            # If a student takes multiple courses, every combination conflicts
            for i in range(len(course_list)):
                for j in range(i + 1, len(course_list)):
                    # Sort them alphabetically to ensure uniformity e.g., (A, B) instead of (B, A)
                    pair = tuple(sorted([course_list[i], course_list[j]]))
                    conflicts.add(pair)
        return conflicts

    def display_conflicts(self):
        print("\n--- 🔍 Detected Course Conflicts ---")
        conflicts = self.get_conflicts()
        if not conflicts:
            print("🕊️ No student resource schedule conflicts found.")
        else:
            for c1, c2 in conflicts:
                print(f"🔗 {c1} ↔️ {c2} (Shared students exist)")

    def generate_timetable(self):
        print("\n--- ⚡ Generating Timetable ---")
        if not self.courses:
            print("❌ No courses to schedule.")
            return

        # Clear out previous schedule calculations
        self.timetable = {slot: [] for slot in self.slots}
        conflicts = self.get_conflicts()

        # Simple Greedy Graph Coloring Algorithm
        for course in self.courses:
            assigned = False
            for slot in self.slots:
                # Check if scheduling this course here clashes with anything already in this slot
                has_clash = False
                for scheduled_course in self.timetable[slot]:
                    pair = tuple(sorted([course, scheduled_course]))
                    if pair in conflicts:
                        has_clash = True
                        break
                
                # If safe, schedule it here
                if not has_clash:
                    self.timetable[slot].append(course)
                    assigned = True
                    break
            
            if not assigned:
                print(f"❌ Critical Alert: Could not fit {course} cleanly into any available slot without a conflict!")
                print("💡 Suggestion: Allocate more slots or adjust course registrations.")
                return

        print("🎉 Timetable generated successfully with 0 conflicts!")

    def view_timetable(self):
        print("\n--- 📅 TIMETABLE REPORT ---")
        
        # Check if we actually populated any exams yet
        is_empty = all(len(courses) == 0 for courses in self.timetable.values())
        if is_empty:
            print("⚠️ The timetable hasn't been generated yet. Please select option 3 first.")
            return

        for slot, courses in self.timetable.items():
            print(f"\n📌 {slot}")
            print("-" * len(slot))
            if not courses:
                print("   (Free Slot / No Exams Scheduled)")
            else:
                for course in courses:
                    print(f"  • {course}")


def main():
    system = TimetableSystem()
    
    # Pre-loading your prompt's exact testing data for immediate usability
    system.courses = ["MTH101", "PHY101", "CSC101", "ENG101"]
    system.students = {
        "Student A": ["MTH101", "PHY101"],
        "Student B": ["PHY101", "CSC101"],
        "Student C": ["CSC101", "ENG101"]
    }

    while True:
        print("\n==============================")
        print("   EXAM TIMETABLE GENERATOR   ")
        print("==============================")
        print("1. Add Course")
        print("2. Register Students")
        print("3. Generate Timetable")
        print("4. View Timetable")
        print("5. Detect Conflicts")
        print("6. Exit")
        
        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            system.add_course()
        elif choice == "2":
            system.register_student()
        elif choice == "3":
            system.generate_timetable()
        elif choice == "4":
            system.view_timetable()
        elif choice == "5":
            system.display_conflicts()
        elif choice == "6":
            print("\nExiting system. Good luck with your exams!")
            break
        else:
            print("❌ Invalid option. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()