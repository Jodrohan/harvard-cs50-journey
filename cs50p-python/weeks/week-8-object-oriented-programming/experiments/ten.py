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
        # Setting self.score here automatically triggers the @score.setter below
        self.score = 0
        
    @property
    def score(self):
        # Getter: Returns the protected internal variable
        return self._score
        
    @score.setter
    def score(self, value):
        # Setter: Validates the data before allowing the assignment
        if value < 0 or value > 10:
            raise ValueError("Score must be between 0 and 10")
        # Assign to the protected variable to avoid infinite recursion
        self._score = value
        
    def award_point(self):
        # Because we use self.score, this routes through our setter validation!
        self.score += 1
        
    def __str__(self):
        # Magic method: defines what prints when we call print(quiz_object)
        return f"{self.student} scored {self.score}/10"
        
    @classmethod
    def perfect_score(cls, student):
        # cls(student) is equivalent to calling Quiz(student)
        quiz = cls(student)
        quiz.score = 10
        return quiz

def main():
    # Test standard initialization and instance methods
    q = Quiz("Alice")
    q.award_point()
    q.award_point()
    print(q)  # Expected: Alice scored 2/10
    
    # Test the class method (acting as an alternative constructor)
    genius = Quiz.perfect_score("Carter")
    print(genius)  # Expected: Carter scored 10/10

if __name__ == "__main__":
    main()