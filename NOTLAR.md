# Geliştirme Notları

## Ne denedim
Eğitim kodunu (`train_model.py`) ve servis kodunu (`main.py`) ayırdım.

Model olarak HistGradientBoostingRegressor kullandım, çünkü hızlı ve ölçekleme gerektirmiyor.

Başarılı, yanlış türde ve eksik alanlı istekleri `ornek_istekler.py` ve Swagger ile denedim.


## Ne yanlış gitti, nasıl düzelttim
`pip` komutu tanınmadı. Python'u kurup sanal ortam içinde `python -m pip` kullandım.

Python 3.15 ile `pandas` kurulamadı, kaynaktan derleme hata verdi. Python 3.13 ile yeni bir sanal ortam kurunca kurulum tamamlandı.

İlk çalıştırmada scikit-learn'ün yüklenmesi çok uzun sürdü ve komutu durdurdum. Tekrar çalıştırınca eğitim sonuçlandı.

GitHub'da akış şeması çizim olarak açılmadı. Şemayı PNG resmi olarak ekledim.

Swagger'daki 422 örneği gerçek hata yanıtıyla uyuşmuyordu. `HataYaniti` modeli eklenerek düzeltildi.


## Yapay zeka kullanımı
Projeyi geliştirirken Claude'dan yardım aldım. İlk kod testleri, veriye erişilemeyen bir ortamda rastgele deneme verisiyle yapıldı; o sonuçlar projeye eklenmedi.
