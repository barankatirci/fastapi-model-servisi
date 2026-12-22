"""Kaydedilmiş modeli FastAPI ile servis eder. Çalıştırma: uvicorn main:app"""

from contextlib import asynccontextmanager
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

MODEL_YOLU = Path(__file__).parent / "model.joblib"
modeller = {}  # yüklenen model burada tutulur


class EvBilgisi(BaseModel):
    """/predict için beklenen veri. Alan adları eğitim verisindeki sütunlarla aynıdır."""

    model_config = ConfigDict(
        strict=True,  # "8.3" gibi metinler sayıya çevrilmez, hata verir
        extra="forbid",  # fazladan veya yanlış yazılmış alan kabul edilmez
        allow_inf_nan=False,  # sonsuz ve NaN kabul edilmez
        json_schema_extra={
            "example": {
                "MedInc": 8.3252,
                "HouseAge": 41,
                "AveRooms": 6.98,
                "AveBedrms": 1.02,
                "Population": 322,
                "AveOccup": 2.55,
                "Latitude": 37.88,
                "Longitude": -122.23,
            }
        },
    )

    MedInc: float = Field(gt=0, description="Bölgedeki medyan gelir (10.000 $)")
    HouseAge: float = Field(ge=0, description="Bölgedeki medyan ev yaşı")
    AveRooms: float = Field(gt=0, description="Hane başına ortalama oda")
    AveBedrms: float = Field(gt=0, description="Hane başına ortalama yatak odası")
    Population: float = Field(gt=0, description="Bölge nüfusu")
    AveOccup: float = Field(gt=0, description="Hane başına ortalama kişi")
    Latitude: float = Field(ge=32, le=42, description="Enlem (California)")
    Longitude: float = Field(ge=-125, le=-114, description="Boylam (California)")


class TahminSonucu(BaseModel):
    tahmin: float = Field(description="Medyan ev değeri (100.000 $)")
    tahmin_usd: int = Field(description="Medyan ev değeri (dolar)")


class Hata(BaseModel):
    alan: str
    mesaj: str
    tur: str


class HataYaniti(BaseModel):
    hatalar: list[Hata]


@asynccontextmanager
async def yasam_dongusu(app: FastAPI):
    """Uygulama açılırken modeli bir kez yükler."""
    if MODEL_YOLU.exists():
        modeller["ev"] = joblib.load(MODEL_YOLU)
    yield
    modeller.clear()


app = FastAPI(title="California Ev Fiyatı Tahmin Servisi", lifespan=yasam_dongusu)


@app.exception_handler(RequestValidationError)
async def dogrulama_hatasi(request: Request, hata: RequestValidationError):
    """Hatalı veya eksik veride 422 ve anlaşılır bir hata listesi döndürür."""
    hatalar = [
        {"alan": ".".join(str(p) for p in h["loc"]), "mesaj": h["msg"], "tur": h["type"]}
        for h in hata.errors()
    ]
    return JSONResponse(status_code=422, content={"hatalar": hatalar})


@app.get("/health")
def health():
    """Servisin ve modelin hazır olup olmadığını bildirir."""
    if "ev" not in modeller:
        raise HTTPException(status_code=503, detail="Model yüklenmedi")
    return {"status": "ok", "model_yuklendi": True}


@app.post(
    "/predict",
    response_model=TahminSonucu,
    responses={422: {"model": HataYaniti}},  # Swagger'da doğru hata örneği görünsün
)
def predict(ev: EvBilgisi):
    """Gönderilen bilgilere göre ev değerini tahmin eder."""
    if "ev" not in modeller:
        raise HTTPException(status_code=503, detail="Model yüklenmedi")
    veri = pd.DataFrame([ev.model_dump()])
    tahmin = float(modeller["ev"].predict(veri)[0])
    return TahminSonucu(tahmin=round(tahmin, 4), tahmin_usd=round(tahmin * 100_000))
