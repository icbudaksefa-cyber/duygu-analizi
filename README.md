# Ses ve Metin Tabanlı Çok Modlu Duygu Analizi (Multimodal Emotion Analysis)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/icbudaksefa-siber/duygu-analizi/blob/main/train_colab.ipynb)
Bu proje, ses kayıtları ve metin verileri üzerinden derin öğrenme modelleri kullanarak duygu analizi gerçekleştiren çok modlu (multimodal) bir yapay zeka sistemidir.

## 🔗 Eğitilmiş Modeller (Hugging Face)
* **Metin Duygu Analizi Modeli:** [User1916/duygu-metin](https://huggingface.co/User1916/duygu-metin)
* **Ses Duygu Analizi Modeli:** [User1916/duygu-ses](https://huggingface.co/User1916/duygu-ses)

## 📊 Model Performans Sonuçları

### Genel Karşılaştırma
| Model Türü | Test Veri Sayısı | Doğruluk (Accuracy) | Macro F1-Score | Weighted F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Metin Modeli** | 48.965 | **%96.71** | **0.9421** | **0.9667** |
| **Ses Modeli** | 130 | **%85.38** | **0.8487** | **0.8530** |

### Sınıf Bazında Detaylı Metrikler

**1. Metin Modeli (`User1916/duygu-metin`)**
| Duygu Sınıfı | Precision | Recall | F1-Score | Destek (Örnek Sayısı) |
| :--- | :---: | :---: | :---: | :---: |
| **Negative (Olumsuz)** | 0.8837 | 0.8354 | 0.8589 | 5.656 |
| **Neutral (Nötr)** | 0.9969 | 0.9988 | 0.9978 | 17.092 |
| **Positive (Olumlu)** | 0.9647 | 0.9749 | 0.9697 | 26.217 |

**2. Ses Modeli (`User1916/duygu-ses`)**
| Duygu Sınıfı | Precision | Recall | F1-Score | Destek (Örnek Sayısı) |
| :--- | :---: | :---: | :---: | :---: |
| **Angry (Kızgın)** | 1.0000 | 0.8966 | 0.9455 | 29 |
| **Calm (Sakin)** | 0.8511 | 0.9302 | 0.8889 | 43 |
| **Happy (Mutlu)** | 0.7813 | 0.8621 | 0.8197 | 29 |
| **Sad (Üzgün)** | 0.8000 | 0.6897 | 0.7407 | 29 |

## 📈 Karmaşıklık Matrisleri (Confusion Matrices)

| Metin Modeli Karmaşıklık Matrisi | Ses Modeli Karmaşıklık Matrisi |
| :---: | :---: |
| ![Text Confusion Matrix](text_confusion.png) | ![Audio Confusion Matrix](audio_confusion.png) |

## 🚀 Kurulum ve Kullanım
1. Sayfanın en üstündeki **Open in Colab** rozetine tıklayarak not defterini Google Colab üzerinde açın.
2. Hugging Face üzerindeki eğitilmiş modelleri çeken ve `app.py` arayüzünü başlatan hücreleri çalıştırın.
3. Oluşan Gradio `public URL` bağlantısı üzerinden canlı ses ve metin duygu analizi testlerini gerçekleştirin.
