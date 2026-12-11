class BatchGrader():
    def process_grades(self, assignment_list, student_profile):
        for assignments in assignment_list:
            details = assignments.get_details()
            print(details)
            
            score = assignments.grade_work()
            student_profile.add_points(score)

            print(f"Points Earned: {score}")

        print(
            f"\nFinal Grade Processed! "
            f"Total Score: {student_profile.get_current_score()}"
        )
