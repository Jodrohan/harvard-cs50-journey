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