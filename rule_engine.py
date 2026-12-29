class RuleEngine:
    """Simple if-then rules that also explain the result."""

    def predict(self, student):
        average = student.average()

        fail = []
        if student.attendance < 60:
            fail.append("attendance below 60%")
        if average < 40:
            fail.append("average below 40%")
        if student.midterm < 30:
            fail.append("mid-term below 30%")
        if fail:
            return "Likely Fail", ", ".join(fail)

        risk = []
        if student.attendance < 75:
            risk.append("attendance below 75%")
        if average < 60:
            risk.append("average below 60%")
        if student.midterm < 50:
            risk.append("mid-term below 50%")
        if risk:
            return "At Risk", ", ".join(risk)

        return "Likely Pass", "attendance and marks are satisfactory"
