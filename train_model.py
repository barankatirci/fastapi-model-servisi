"""California Housing verisiyle ev fiyatı tahmin modeli eğitir.

Çıktılar:
    model.joblib                  eğitilmiş model
    outputs/metrics.json          eğitim ve test sonuçları
    outputs/gercek_vs_tahmin.png  test verisi grafiği
"""

import json
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")  # ekran açmadan PNG kaydetmek için
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split

KLASOR = Path(__file__).parent
CIKTI_KLASORU = KLASOR / "outputs"
MODEL_YOLU = KLASOR / "model.joblib"
RASTGELELIK = 42  # her çalıştırmada aynı sonucu almak için


def veriyi_yukle():
    """Veriyi indirir (ilk seferde internet gerekir) ve eğitim/test olarak ayırır."""
    X, y = fetch_california_housing(return_X_y=True, as_frame=True)
    return train_test_split(X, y, test_size=0.2, random_state=RASTGELELIK)


def modeli_egit(X_egitim, y_egitim):
    """Gradient boosting regresyon modeli eğitir."""
    model = HistGradientBoostingRegressor(random_state=RASTGELELIK)
    model.fit(X_egitim, y_egitim)
    return model


def modeli_olc(model, X, y):
    """MAE, RMSE ve R2 değerlerini hesaplar. MAE ve RMSE birimi: 100.000 dolar."""
    tahmin = model.predict(X)
    return {
        "MAE": round(float(mean_absolute_error(y, tahmin)), 4),
        "RMSE": round(float(root_mean_squared_error(y, tahmin)), 4),
        "R2": round(float(r2_score(y, tahmin)), 4),
    }


def grafik_ciz(model, X_test, y_test):
    """Gerçek ve tahmin edilen değerleri karşılaştıran grafiği kaydeder."""
    plt.figure(figsize=(6, 6))
    plt.scatter(y_test, model.predict(X_test), s=5, alpha=0.3)
    sinirlar = [y_test.min(), y_test.max()]
    plt.plot(sinirlar, sinirlar, color="red", label="Kusursuz tahmin")
    plt.xlabel("Gerçek değer (100.000 $)")
    plt.ylabel("Tahmin (100.000 $)")
    plt.title("Test verisi: gerçek ve tahmin")
    plt.legend()
    plt.tight_layout()
    plt.savefig(CIKTI_KLASORU / "gercek_vs_tahmin.png", dpi=120)
    plt.close()


def main():
    CIKTI_KLASORU.mkdir(exist_ok=True)
    X_egitim, X_test, y_egitim, y_test = veriyi_yukle()

    model = modeli_egit(X_egitim, y_egitim)
    joblib.dump(model, MODEL_YOLU)

    sonuclar = {
        "egitim_ornek_sayisi": len(X_egitim),
        "test_ornek_sayisi": len(X_test),
        "egitim": modeli_olc(model, X_egitim, y_egitim),
        "test": modeli_olc(model, X_test, y_test),
    }
    metin = json.dumps(sonuclar, indent=2, ensure_ascii=False)
    (CIKTI_KLASORU / "metrics.json").write_text(metin, encoding="utf-8")
    grafik_ciz(model, X_test, y_test)
    print(metin)


if __name__ == "__main__":
    main()
