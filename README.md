# Task 2: Chatbot for FAQs

Topic: an online shopping store (sample data; replace with your own).

| Task requirement | Where it is done |
|---|---|
| Collect FAQs related to a topic or product (questions and answers) | `faqs.json` |
| Preprocess text with NLTK/SpaCy (tokenize, clean, etc.) | `preprocess()` in `chatbot.py` (NLTK) |
| Match user questions using cosine similarity or intent matching | `FAQBot.reply()` (TF-IDF + cosine similarity) |
| Display the best matching answer as a chatbot response | `chatbot.py` (terminal) and `app.py` |
| Optional: simple chat UI | `app.py` (Streamlit) |

## Run (Python 3.8+)
    pip install -r requirements.txt
    streamlit run app.py      # chat UI
    python chatbot.py         # terminal version

The first run needs internet to download the NLTK data.

## Limitation
Matching is based on shared words, so a question using only synonyms
("money back") may not match. Add more phrasings to `faqs.json` to improve it.
