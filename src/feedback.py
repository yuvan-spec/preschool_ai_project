class Feedback:
    def provide_feedback(self, student_id, assessment_results):
        feedback = []
        if assessment_results < 50:
            feedback.append("Needs improvement in this area. Focus on hands-on activities.")
        else:
            feedback.append("Great progress! Keep up the good work!")

        return feedback
