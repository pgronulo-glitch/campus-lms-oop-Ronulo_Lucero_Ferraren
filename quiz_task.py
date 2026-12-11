from base_task import AcademicTask


class Quiz(AcademicTask):#setter

    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)

        self.__total_questions = total_questions
        self.__correct_answers = 0

    def submit_work(self, correct_answers):

        if correct_answers < 0:
            raise ValueError("Correct answers cannot be negative!")

        if correct_answers > self.__total_questions:
            raise ValueError("Correct answers exceed total questions!")

        self.__correct_answers = correct_answers #this line sets a value

        print(f"Quiz submitted: {self.title}")

    def grade_work(self): #getter

        self.is_graded = True

        score = (
            self.__correct_answers / self.__total_questions #this divides amount of correct answers with total questions which gives percentage times points which gives score
        ) * self.max_points

        return score

    def get_details(self):# getter

        print(
            f"[QUIZ] {self.title} - "
            f"Max Points: {self.max_points}"
        )
