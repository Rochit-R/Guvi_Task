import os
os.environ["TRANSFORMERS_NO_TF"] = "1"

from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
import torch
import nltk
from nltk.tokenize import sent_tokenize
from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk.data.path.append('./nltk_data')
embed_model = SentenceTransformer('all-MiniLM-L6-v2')
generator = pipeline('text-generation', model='gpt2', device=0 if torch.cuda.is_available() else -1)
summarizer = pipeline('summarization', model='facebook/bart-large-cnn', device=0 if torch.cuda.is_available() else -1)
sia = SentimentIntensityAnalyzer()

def load_corpus(path='data/knowledge.txt'):
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write("This is the initial knowledge base.")
    with open(path, 'r', encoding='utf-8') as f:
        raw = f.read().strip()
    entries = [e.strip() for e in raw.split("\n\n") if e.strip()]
    return entries

def retrieve_relevant(query, corpus, top_k=3):
    corpus_embeddings = embed_model.encode(corpus, convert_to_tensor=True)
    query_embedding = embed_model.encode(query, convert_to_tensor=True)
    cos_scores = util.cos_sim(query_embedding, corpus_embeddings)[0]
    top_results = torch.topk(cos_scores, k=min(top_k, len(corpus))).indices.tolist()
    return [corpus[i] for i in top_results]

def generate_from_prompt(prompt, temperature=0.6):
    output = generator(prompt, max_new_tokens=120, do_sample=True, temperature=temperature)
    return output[0]['generated_text']

def refine_response(query, retrieved, temperature=0.6):
    context = "\n".join(retrieved)
    prompt = f"Use the context below to answer clearly and factually.\n\nContext:\n{context}\n\nQuestion: {query}\nAnswer:"
    generated = generate_from_prompt(prompt, temperature)
    return generated.strip()

def summarize_text(text, max_length=150):
    sentences = sent_tokenize(text)
    if len(sentences) < 3:
        return text
    summary = summarizer(text, max_length=max_length, min_length=40, do_sample=False)
    return summary[0]['summary_text']

def sentiment_of_text(text):
    return sia.polarity_scores(text)

def process_query_full(query, corpus, top_k=3, temperature=0.6):
    retrieved = retrieve_relevant(query, corpus, top_k)
    refined = refine_response(query, retrieved, temperature)
    summary = summarize_text(refined, max_length=120)
    sentiment = sentiment_of_text(refined)
    return {'answer': refined, 'summary': summary, 'sources': retrieved, 'sentiment': sentiment}