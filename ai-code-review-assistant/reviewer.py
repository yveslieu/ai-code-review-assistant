class CodeReviewer:
    def review(self, code):
        feedback = []

        if "print" in code:
            feedback.append("Uses output statements correctly.")

        if "range" in code:
            feedback.append("Loop structure detected.")

        if ":" not in code:
            feedback.append("Possible syntax issue: missing colon.")

        feedback.append("Code readability score: 8/10")
        feedback.append("Suggested improvement: add comments and modularize logic.")

        return feedback
