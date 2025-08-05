import validators
from newspaper import Article
from readability import Document
from bs4 import BeautifulSoup

def is_url(text: str) -> bool:
    """Cek apakah input adalah URL valid."""
    return validators.url(text)

def extract_text_from_url(url: str) -> str | None:
    """Ekstrak teks dari URL artikel menggunakan newspaper3k dan readability."""
    if not is_url(url):
        return None

    try:
        article = Article(url)
        article.download()
        article.parse()
        doc = Document(article.html)
        soup = BeautifulSoup(doc.summary(), 'html.parser')
        return soup.get_text(separator=' ', strip=True)
    except Exception:
        return None