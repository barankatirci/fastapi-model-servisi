"""Başarılı, hatalı ve eksik alanlı istekleri dener, yanıtları outputs/ içine yazar."""

import json
from pathlib import Path

from fastapi.testclient import TestClient

from main import EvBilgisi, app

CIKTI_YOLU = Path(__file__).parent / "outputs" / "api_ornekleri.json"


def ornekleri_hazirla():
    """Bir doğru istek ve ondan türetilen iki bozuk istek döndürür."""
    dogru = EvBilgisi.model_config["json_schema_extra"]["example"]
    hatali = {**dogru, "MedInc": "yuksek"}
    eksik = {alan: deger for alan, deger in dogru.items() if alan != "Latitude"}
    return {"basarili": dogru, "hatali_tur": hatali, "eksik_alan": eksik}


def istekleri_gonder():
    """Her örneği /predict adresine gönderir ve sonuçları toplar."""
    sonuclar = {}
    with TestClient(app) as istemci:  # with: model yüklensin diye
        for ad, govde in ornekleri_hazirla().items():
            yanit = istemci.post("/predict", json=govde)
            sonuclar[ad] = {"istek": govde, "durum_kodu": yanit.status_code, "yanit": yanit.json()}
    return sonuclar


if __name__ == "__main__":
    CIKTI_YOLU.parent.mkdir(exist_ok=True)
    metin = json.dumps(istekleri_gonder(), indent=2, ensure_ascii=False)
    CIKTI_YOLU.write_text(metin, encoding="utf-8")
    print(metin)
