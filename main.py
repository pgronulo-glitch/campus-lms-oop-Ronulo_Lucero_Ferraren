
from student import StudentProfile
from portal import CoursePortal

from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader


student = StudentProfile(
    "Prince Ronulo",
    "2026001",
    40
)

portal = CoursePortal("Computer Science 3")


print("================================")
print("       FINALS WEEK SYSTEM")
print("================================")

portal.accept_submission(student.student_name)

quiz1 = Quiz("OOP Quiz", 10, 10)
quiz2 = Quiz("Python Quiz", 10, 20)

essay1 = Essay("OOP Essay", 10, 500)
essay2 = Essay("Python Essay", 10, 1000)

quiz1.submit_work(8)
quiz2.submit_work(15)

essay1.submit_work(600)
essay2.submit_work(400)

assignments = [
    quiz1,
    essay1,
    quiz2,
    essay2
]

grader = BatchGrader()

grader.process_grades(assignments, student)

portal.lock_portal()

try:
    portal.accept_submission(student.student_name)

except ValueError as error:
    print(error)

print("\n================================")
print("          FINAL SUMMARY")
print("================================")

print("Student:", student.student_name)

print("Student ID:", student.student_id)

print("Total Score:", student.get_current_score())

print("Maximum Score:", student.max_points)
