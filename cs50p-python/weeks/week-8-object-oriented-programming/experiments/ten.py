"""
Implement a class called Quiz that represents a student's 10-point quiz.

Requirements:
- __init__(self, student): Initializes the quiz with the student's name (str) 
  and a starting score of 0.
- score (property): A getter that returns the current score.
- score (setter): A setter that updates the score. Must raise a ValueError 
  if the provided value is less than 0 or greater than 10.
- award_point(self): Increments the student's score by 1.
- __str__(self): Returns a string in the exact format: "[student] scored [score]/10" 
  (e.g., "David scored 8/10").
- perfect_score(cls, student): A class method that returns a new Quiz instance 
  for the given student with the score set directly to 10.
"""
class Quiz:
    def __init__(self, student):
        self.student = student
        self.score = 0
        
    @property
    def score(self):
        return self._score
        
    @score.setter
    def score(self, value):
        if value < 0 or value > 10:
            raise ValueError("Score must be between 0 and 10")
        self._score = value
        
    def award_point(self):
        self.score += 1
        
    def __str__(self):
        return f"{self.student} scored {self.score}/10"
        
    @classmethod
    def perfect_score(cls, student):
        quiz = cls(student)
        quiz.score = 10
        return quiz

def main():
    
    q = Quiz("Alice")
    q.award_point()
    q.award_point()
    print(q)  
    
    
    genius = Quiz.perfect_score("Carter")
    print(genius)  

if __name__ == "__main__":
    main()