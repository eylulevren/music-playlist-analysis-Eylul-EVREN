# music-playlist-analysis-Eylul-EVREN
# 🎵 Music Playlist Analysis System

Python ile yazılmış bir müzik çalma listesi analiz uygulaması.

---

## 📌 Proje Amacı

Bu proje, bir müzik çalma listesindeki şarkıları analiz etmek için çeşitli Python metodları kullanmaktadır. Şarkıların **süre**, **dinlenme sayısı** ve **sanatçı** bilgilerine göre istatistiksel analizler yapılır ve sonuçlar düzenli bir çıktı formatında sunulur.

---

## 📁 Dosya Yapısı

```
music-playlist-analysis-ad-soyad/
├── main.py       # Ana program dosyası
└── README.md     # Proje açıklama dosyası
```

---

## ⚙️ Metod Açıklamaları

| Metod | Açıklama |
|---|---|
| `get_total_duration(songs)` | Tüm şarkıların toplam süresini hesaplar (saniye). |
| `get_most_played_song(songs)` | En çok dinlenen şarkıyı döndürür. |
| `get_average_duration(songs)` | Ortalama şarkı süresini hesaplar. |
| `print_playlist(songs)` | Çalma listesini tablo formatında ekrana yazar. |
| `get_longest_song(songs)` | ⭐ BONUS – En uzun şarkıyı bulur. |
| `filter_by_artist(songs, artist_name)` | ⭐ BONUS – Belirtilen sanatçının şarkılarını filtreler. |
| `sort_by_play_count(songs)` | ⭐ BONUS – Şarkıları dinlenme sayısına göre sıralar. |
| `format_seconds(seconds)` | Saniyeyi `dk:sn` formatına çevirir (yardımcı fonksiyon). |
| `main()` | Programın giriş noktası; tüm metodları çağırır. |

---

## 🗂️ Veri Yapısı

Her şarkı bir Python **sözlüğü (dict)** olarak tanımlanmıştır ve bu sözlükler bir **liste** içinde tutulmaktadır:

```python
songs = [
    {
        "sarki_adi": "Blinding Lights",
        "sanatci": "The Weeknd",
        "sure": 200,               # saniye cinsinden
        "dinlenme_sayisi": 3_800_000_000
    },
    # ...
]
```

---

## ▶️ Çalıştırma

Python 3.x yüklü olduğundan emin olun, ardından terminal üzerinden çalıştırın:

```bash
python main.py
```

Herhangi bir harici kütüphane **gerekmez**; yalnızca standart Python kullanılmaktadır.

---

## 📊 Örnek Çıktı

```
🎵  MÜZİK ÇALMA LİSTESİ ANALİZ SİSTEMİ  🎵

============================================================
#    Şarkı Adı                 Sanatçı            Süre     Dinlenme
============================================================
1    Blinding Lights           The Weeknd         3:20     3,800,000,000
2    Shape of You              Ed Sheeran         3:54     3,500,000,000
...
============================================================

📊 Toplam süre          : 27:20 (1640 saniye)
📊 Ortalama şarkı süresi: 3:54
🏆 En çok dinlenen şarkı: "Blinding Lights" – The Weeknd (3,800,000,000 dinlenme)
⏱️  En uzun şarkı        : "Hotel California" – Eagles (6:31)
```



