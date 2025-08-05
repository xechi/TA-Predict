import re
import emoji
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from fastapi import HTTPException
from keras.models import load_model
from sentence_transformers import SentenceTransformer
from app.utils.extract_news import is_url, extract_text_from_url
from app.utils.ner_validator import is_relevant_to_prabowo_gibran

# Load kamus alay
kamus_url = "https://raw.githubusercontent.com/nasalsabila/kamus-alay/master/colloquial-indonesian-lexicon.csv"
kamus = pd.read_csv(kamus_url, header=None, index_col=0).to_dict()[1]

# Load model dan embedder
embedder = SentenceTransformer("firqaaa/indo-sentence-bert-base")
model = load_model("app/models/model_complete.keras")

def clean_and_normalize(text: str) -> str:
    """Normalisasi dan bersihkan teks dari noise."""
    text = text.lower()
    text = emoji.replace_emoji(text, "")
    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'\n+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return ' '.join([kamus.get(word, word) for word in text.split()])

def get_text_from_input(text_or_url: str) -> str | None:
    """Deteksi URL atau teks biasa dan ekstrak konten."""
    if not text_or_url or not text_or_url.strip():
        return None
    return extract_text_from_url(text_or_url) if is_url(text_or_url) else text_or_url.strip()

async def predict_hoax(request_body: dict) -> dict:
    """Prediksi apakah teks adalah hoaks atau fakta."""
    input_text = request_body.get("text")
    if not input_text:
        raise HTTPException(status_code=400, detail="Teks tidak boleh kosong.")

    extracted_text = get_text_from_input(input_text)
    if not extracted_text:
        raise HTTPException(status_code=400, detail="Gagal mengekstrak konten dari URL.")

    if len(extracted_text.split()) < 30:
        raise HTTPException(
            status_code=400, detail="Teks minimal 30 kata atau gunakan link berita.")

    if not is_relevant_to_prabowo_gibran(extracted_text):
        raise HTTPException(status_code=422, detail="Berita tidak relevan dengan Prabowo-Gibran atau pemerintahan.")

    cleaned = clean_and_normalize(extracted_text)
    embedding = embedder.encode([cleaned]).reshape((1, 1, -1))
    prob = model.predict(embedding)[0][0]
    label = "Hoaks" if prob < 0.5 else "Fakta"

    return {
        "news": extracted_text,
        "prediction": label,
        "confidence": round(float(prob) * 100, 2)
    }