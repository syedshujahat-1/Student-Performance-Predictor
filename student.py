import numpy as np


class Student:
    """Stores one student's marks and attendance (all in percent)."""

    def __init__(self, student_id, name, attendance, quiz, assignment, midterm):
        self.student_id = student_id
        self.name = name
        self.attendance = attendance
        self.quiz = quiz
        self.assignment = assignment
        self.midterm = midterm

    def average(self):
        return float(np.mean([self.quiz, self.assignment, self.midterm]))
