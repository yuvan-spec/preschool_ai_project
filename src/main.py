from doctest import Example
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.database import Database
from src.nlp_analysis import NLPAnalysis
from src.exercise_generator import ExerciseGenerator
from src.recommendations import Recommendations
from src.feedback import Feedback
from src.ai_integration import AIIntegration

def main():
    db = Database()
    nlp = NLPAnalysis()
    exercise_gen = ExerciseGenerator()
    recommendations = Recommendations()
    feedback = Feedback()
    ai = AIIntegration()

    print("Please enter the class summary:")
    summary = input() 

    student_learning_type = nlp.analyze_summary(summary)

    #Database (Example with student_id = 1)
    db.store_student_data(1, student_learning_type['visual'], student_learning_type['auditory'], student_learning_type['kinesthetic'])

    file_path = exercise_gen.generate_exercise_pdf(1, student_learning_type)
    print(f"Generated Exercise PDF: {file_path}")

    rec = recommendations.generate_classroom_activities(student_learning_type)
    print(f"Classroom Recommendations: {rec}")

    assessment_results = 45
    feedback_response = feedback.provide_feedback(1, assessment_results)
    print(f"Feedback: {feedback_response}")

    teacher_question = "What activities can help auditory learners?"
    chat_response = ai.chat_with_teacher(teacher_question)
    print(f"ChatGPT Response: {chat_response}")

if __name__ == "__main__":
    main()
