class BatchGrader():
    def process_grades(self, assignment_list, student_profile):
        for assignments in assignment_list:
            details = assignments.get_details()
            print(details)
            
            score = assignments.grade_work()
            student_profile.add_points(score)
