"""FAQ matching: NLTK preprocessing + TF-IDF + cosine similarity."""
import json
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

for package in ("punkt", "punkt_tab", "stopwords", "wordnet"):
    nltk.download(package, quiet=True)

STOP_WORDS = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()
FALLBACK = "Sorry, I don't have an answer for that. Please try rephrasing your question."


def preprocess(text):
    """Lowercase, tokenize, drop punctuation and stop words, lemmatize."""
    tokens = word_tokenize(text.lower())
    words = [t for t in tokens if t.isalnum() and t not in STOP_WORDS]
    # Verb form first, then noun form: "tracking" -> "track", "charges" -> "charge"
    return " ".join(lemmatizer.lemmatize(lemmatizer.lemmatize(w, "v")) for w in words)


class FAQBot:
    def __init__(self, path=Path(__file__).with_name("faqs.json"), threshold=0.25):
        self.faqs = json.loads(Path(path).read_text(encoding="utf-8"))
        self.threshold = threshold
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(
            [
                preprocess(" ".join([f["question"], *f.get("aliases", [])]))
                for f in self.faqs
            ])

    def reply(self, question):
        """Return (answer, matched FAQ question or None, similarity score)."""
        vector = self.vectorizer.transform([preprocess(question)])
        scores = cosine_similarity(vector, self.matrix)[0]
        best = scores.argmax()
        if scores[best] < self.threshold:
            return FALLBACK, None, float(scores[best])
        faq = self.faqs[best]
        return faq["answer"], faq["question"], float(scores[best])


if __name__ == "__main__":
    bot = FAQBot()
    print("Ask a question (type 'quit' to exit).")
    while (q := input("You: ").strip()).lower() != "quit":
        print("Bot:", bot.reply(q)[0])
