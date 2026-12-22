# Geliştirme Süreci

1. Projeye önce eğitim kodunu (`train_model.py`) ve servis kodunu (`main.py`) ayırarak başladım.
2. Model olarak HistGradientBoostingRegressor seçtim, çünkü eğitimi hızlıdır, ölçekleme gerektirmez ve model dosyasının küçük kalmasını bekliyorum.
3. Pydantic'te `strict=True` kullandım; böylece "8.3" gibi metinler sessizce sayıya çevrilmiyor.
4. Testte NaN ve sonsuz değerleri de denedim ve bunların 422 ile reddedildiğini gördüm.
5. Swagger ekranında 422 örneğinin gerçek yanıtla uyuşmadığını fark edip `HataYaniti` modelini ekledim.
6. Geliştirme ortamında veri indirme sitesi kapalı olduğu için kodu önce rastgele üretilmiş deneme verisiyle sınadım; bu sonuçlar projeye eklenmedi.
7. Projeyi geliştirirken yapay zeka asistanı Claude'dan yardım aldım.
