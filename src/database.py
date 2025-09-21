import sqlite3

class Database:
    def __init__(self, db_name='data/students_learning.db'):
        self.db_name = db_name

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_table(self):
        conn = self.connect()
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS students (
                            student_id INTEGER PRIMARY KEY,
                            name TEXT,
                            visual REAL,
                            auditory REAL,
                            kinesthetic REAL,
                            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )''')
        conn.commit()
        conn.close()

    def store_student_data(self, student_id, visual, auditory, kinesthetic):
        """Store or update student data in the database."""
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute('''INSERT OR REPLACE INTO students (student_id, visual, auditory, kinesthetic)
                          VALUES (?, ?, ?, ?)''', 
                       (student_id, visual, auditory, kinesthetic))
        conn.commit()
        conn.close()
