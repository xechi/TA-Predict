from fastapi import APIRouter, Request, HTTPException
from app.controllers.news_controller import predict_hoax

router = APIRouter()

@router.post("/predict", summary="Prediksi hoaks dari teks atau URL")
async def predict_endpoint(request: Request):
    """
    Endpoint untuk memprediksi apakah input berita merupakan hoaks.
    """
    try:
        body = await request.json()
        return await predict_hoax(body)
    except HTTPException as e:
        raise e
    except Exception:
        raise HTTPException(status_code=500, detail="Terjadi kesalahan di server.")