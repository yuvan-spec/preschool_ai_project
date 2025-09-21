import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from collections import Counter

nltk.download('punkt')
nltk.download('stopwords')

class NLPAnalysis:
    def __init__(self):
        self.learning_types = {
            'visual': ['see', 'look', 'watch', 'visual'],
            'auditory': ['hear', 'listen', 'sound', 'auditory'],
            'kinesthetic': ['do', 'move', 'hands-on', 'touch']
        }

    def analyze_summary(self, summary):
        words = word_tokenize(summary.lower())
        stop_words = set(stopwords.words('english'))
        filtered_words = [word for word in words if word not in stop_words]
        
        word_count = Counter(filtered_words)
        
        learning_scores = {'visual': 0, 'auditory': 0, 'kinesthetic': 0}
        for word, count in word_count.items():
            for learning_type in self.learning_types:
                if word in self.learning_types[learning_type]:
                    learning_scores[learning_type] += count
        
        total_count = sum(learning_scores.values())
        if total_count == 0:
            return {k: 0 for k in learning_scores}

        return {k: (v / total_count) * 100 for k, v in learning_scores.items()}
