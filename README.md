# Ses ve Metin Tabanlı Çok Modlu Duygu Analizi (Multimodal Emotion Analysis)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/icbudaksefa-siber/duygu-analizi/blob/main/tren_colab.ipynb)

Bu proje, ses kayıtları ve metin verileri üzerinden derin öğrenme modelleri kullanarak duygu analizi gerçekleştiren çok modlu (multimodal) bir yapay zeka sistemidir.

## 🔗 Eğitilmiş Modeller (Hugging Face)
* **Metin Duygu Analizi Modeli:** [User1916/duygu-metin](https://huggingface.co/User1916/duygu-metin)
* **Ses Duygu Analizi Modeli:** [User1916/duygu-ses](https://huggingface.co/User1916/duygu-ses)

## 📊 Model Performans Sonuçları

| Model Türü | Kullanılan Mimari / Veri | Doğruluk (Accuracy) | F1-Score | Kayıp (Loss) |
| :--- | :--- | :---: | :---: | :---: |
| **Metin Modeli** | Transformer Tabanlı Sınıflandırıcı | `%--` | `--` | `--` |
| **Ses Modeli** | Ses Sınıflandırma (Audio Classification) | `%--` | `--` | `--` |

*(Not: Eğitim sürecine ait doğruluk/kayıp grafikleri ve karmaşıklık matrisleri `assets/` klasöründe yer almaktadır.)*

## 🚀 Kurulum ve Kullanım
1. Yukarıdaki **Open in Colab** rozetine tıklayarak not defterini Google Colab üzerinde açın.
2. Gerekli kütüphaneleri ve Hugging Face modellerini yükleyen hücreleri sırasıyla çalıştırın.
3. Gradio arayüzü başlatıldığında oluşan `public URL` bağlantısı üzerinden ses veya metin girdisi vererek canlı test yapın.
