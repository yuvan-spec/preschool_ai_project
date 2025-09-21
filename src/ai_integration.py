import openai
import time

openai.api_key = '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'

class AIIntegration:
    def chat_with_teacher(self, question, retries=3):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # Or use "gpt-4"
                messages=[{"role": "user", "content": question}],
                max_tokens=150
            )
            return response['choices'][0]['message']['content'].strip()

        except openai.error.RateLimitError as e:
            if retries > 0:
                wait_time = 30  # initial retry wait time
                print(f"Rate limit exceeded. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)  # Wait before retrying
                return self.chat_with_teacher(question, retries - 1)  # Retry with reduced retries
            else:
                print("Rate limit exceeded, max retries reached.")
                return None  # Return None after max retries

# Usage:
ai = AIIntegration()
teacher_question = "What is the capital of France?"
response = ai.chat_with_teacher(teacher_question)
print(response)
