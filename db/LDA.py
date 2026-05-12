import yake

class TopicClassifier:
    def __init__(self):
        self.vectorizer = yake.KeywordExtractor(lan="ru", n=1, top=5)

    def predict(self, text):
        keywords = self.vectorizer.extract_keywords(text)
        words = [k[0] for k in keywords]
        return words
