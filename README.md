# FastAPI ile Model Servisi

**Öğrenci:** Baran Halil Katırcı

California Housing verisiyle eğitilen bir regresyon modelini FastAPI üzerinden sunan dönem projesi.

## Problem

Bir bölgenin gelir, ev yaşı, oda sayısı, nüfus ve konum bilgilerinden medyan ev değerini tahmin etmek (regresyon) ve eğitilen modeli bir web servisi olarak sunmak.

## Veri kaynağı

Bağlantılara erişim tarihi: 22.12.2026

- California Housing, 1990 ABD nüfus sayımı (20.640 satır, 8 özellik)
- scikit-learn açıklaması: https://scikit-learn.org/1.3/modules/generated/sklearn.datasets.fetch_california_housing.html
- İlk kaynak (StatLib): https://www.dcc.fc.up.pt/~ltorgo/Regression/cal_housing.html

## Çalıştırma

Python 3.13 ile test edildi (3.15 ile bağımlılıklar kurulamıyor). İlk eğitimde veri indirildiği için internet gerekir.

```bash
python -m venv .venv          # Windows: py -3.13 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python train_model.py            # model.joblib ve outputs/ oluşur
python ornek_istekler.py         # örnek istek ve yanıtları kaydeder
uvicorn main:app --reload
```

- Swagger arayüzü: http://127.0.0.1:8000/docs
- Sağlık kontrolü: http://127.0.0.1:8000/health

## API

`POST /predict` gövdesi (tüm alanlar zorunlu, sayı olmalı):

```json
{"MedInc": 8.3252, "HouseAge": 41, "AveRooms": 6.98, "AveBedrms": 1.02,
 "Population": 322, "AveOccup": 2.55, "Latitude": 37.88, "Longitude": -122.23}
```

Yanıttaki `tahmin` 100.000 dolar birimindedir. Eksik, yanlış türde, aralık dışı veya fazladan alan 422 döndürür.

## Sonuçlar

`train_model.py` sonuçları `outputs/metrics.json` dosyasına yazar. Eğitim: 16.512 örnek, test: 4.128 örnek. MAE ve RMSE birimi 100.000 dolardır.

| Küme | MAE | RMSE | R² |
|---|---|---|---|
| Eğitim | 0.2750 | 0.4006 | 0.8799 |
| Test | 0.3111 | 0.4654 | 0.8347 |

Test verisinde ortalama mutlak hata yaklaşık 31.100 dolardır (1990 fiyatlarıyla). Eğitim sonuçlarının testten biraz iyi olması hafif bir aşırı öğrenmeye işaret eder.

![Gerçek ve tahmin](outputs/gercek_vs_tahmin.png)

## Proje çıktıları

- Başarılı, hatalı tür ve eksik alan örnekleri: `outputs/api_ornekleri.json`
- Model sonuçları: `outputs/metrics.json`, `outputs/gercek_vs_tahmin.png`
- Swagger görüntüsü: [docs/swagger.png](docs/swagger.png)
- Akış şeması: [docs/akis_semasi.md](docs/akis_semasi.md)

## Sınırlılıklar

1. Veri 1990 yılına ait, güncel ev fiyatlarını yansıtmaz.
2. Tahmin tek bir evin değil, bir nüfus bloğunun medyan ev değeridir.
3. Hedef değer yaklaşık 500.000 dolarda kesilmiştir, pahalı bölgelerde tahmin düşük kalır.
4. Model yalnızca California için geçerlidir; enlem-boylam sınırları eyaletin dışındaki bazı noktaları da kabul eder.
5. Hiperparametre araması ve çapraz doğrulama yapılmamıştır.
6. Serviste kimlik doğrulama ve istek sınırlama yoktur, yerel kullanım içindir.
