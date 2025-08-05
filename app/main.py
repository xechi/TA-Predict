from fastapi import FastAPI
from app.routes.news_route import router as news_router

app = FastAPI(
    title="API Deteksi Berita Hoaks",
    description="Memprediksi apakah berita merupakan hoaks atau fakta.",
    version="1.0.0"
)

@app.get("/", summary="Cek status API")
def home():
    """Endpoint root untuk memverifikasi bahwa API aktif."""
    return {
        "message": "API Deteksi Berita Hoaks Aktif. Gunakan endpoint POST /api/predict untuk melakukan prediksi."
    }

# Register semua router
app.include_router(news_router, prefix="/api")