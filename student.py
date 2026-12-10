class StudentProfile:
    def __init__(self, student_name, student_id, max_points):
        self.student_name = student_name
        self.student_id = student_id
        self.max_points = max_points
        self.__total_score = 0

    def add_points(self, points):
        self.__total_score += points

    def get_total_score(self):
        return self.__total_score

    def get_current_score(self):
        return self.__total_score

    def display_info(self):
        print("\n===== STUDENT PROFILE =====")
        print(f"Student Name: {self.student_name}")
        print(f"Student ID: {self.student_id}")
        print(f"Maximum Points: {self.max_points}")
        print(f"Total Score: {self.__total_score}")