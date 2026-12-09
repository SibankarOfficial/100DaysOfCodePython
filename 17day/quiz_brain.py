class QuizBrain:
    def __init__(self, question_list):
        self.question_list = question_list
        self.question_number = 0
        self.score = 0

    


    def next_question(self):
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        ans = input(f"Q.{self.question_number}: {current_question.text} (True/False): ")
        if ans == current_question.ans:
            print("You are right.")
            self.score += 1
            print(f"your score : {self.score}/{self.question_number}")
        else:
            print("you are wrong.")
            print(f"your score : {self.score}/{self.question_number}")



    def still_has_question(self):
        # if self.question_number < len(self.question_list):
        #     return True
        return self.question_number < len(self.question_list)
    
        
        