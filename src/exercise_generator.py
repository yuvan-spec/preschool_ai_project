from fpdf import FPDF

class ExerciseGenerator:
    def __init__(self):
        self.pdf = FPDF()

    def generate_exercise_pdf(self, student_id, learning_types):
        self.pdf.add_page()
        self.pdf.set_font("Arial", size=12)

        self.pdf.cell(200, 10, txt=f"Custom Exercises for Student {student_id}", ln=True, align='C')

        if learning_types['visual'] > 50:
            self.pdf.cell(200, 10, txt="Exercise 1: Visual Learning Activity", ln=True)
            self.pdf.cell(200, 10, txt="Draw a picture of your favorite animal.", ln=True)

        if learning_types['auditory'] > 50:
            self.pdf.cell(200, 10, txt="Exercise 2: Auditory Learning Activity", ln=True)
            self.pdf.cell(200, 10, txt="Listen to a short story and answer questions.", ln=True)

        if learning_types['kinesthetic'] > 50:
            self.pdf.cell(200, 10, txt="Exercise 3: Kinesthetic Learning Activity", ln=True)
            self.pdf.cell(200, 10, txt="Perform a movement to demonstrate the concept.", ln=True)

        file_path = f"docs/student_{student_id}_exercises.pdf"
        self.pdf.output(file_path)
        return file_path
