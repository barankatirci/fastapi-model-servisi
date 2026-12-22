# Akış Şeması

```mermaid
flowchart TD
    subgraph Egitim["Eğitim (train_model.py, bir kez)"]
        A[California Housing verisi] --> B[Eğitim %80 / Test %20]
        B --> C[HistGradientBoostingRegressor]
        C --> D[(model.joblib)]
        C --> E[metrics.json ve grafik]
    end
    subgraph Servis["Servis (main.py)"]
        F[İstemci: POST /predict] --> G{Pydantic doğrulaması}
        G -- geçersiz --> H[422 hata listesi]
        G -- geçerli --> I{Model yüklü mü?}
        I -- hayır --> J[503]
        I -- evet --> K[Tahmin]
        K --> L[200 JSON yanıt]
    end
    D --> I
```
