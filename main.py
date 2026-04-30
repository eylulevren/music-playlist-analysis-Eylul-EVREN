# ============================================================
# Music Playlist Analysis System
# Yazar: [Ad Soyad]
# Tarih: 2025
# Aciklama: Bu program bir muzik calarlistesini analiz eder.
#            Sarkilarin suresi, dinlenme sayisi ve sanatci
#            bilgilerini kullanarak cesitli analizler yapar.
# ============================================================


def get_total_duration(songs):
    """
    Tum sarkilarin toplam suresini hesaplar.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    
    Donus:
        int: Toplam sure (saniye cinsinden)
    """
    toplam = 0
    for sarki in songs:
        toplam += sarki["sure"]
    return toplam


def get_most_played_song(songs):
    """
    En cok dinlenen sarkiyi bulur.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    
    Donus:
        dict: En cok dinlenen sarkinin sozlugu
    """
    en_cok = songs[0]  # Ilk sarki ile basliyoruz
    for sarki in songs:
        if sarki["dinlenme_sayisi"] > en_cok["dinlenme_sayisi"]:
            en_cok = sarki
    return en_cok


def get_average_duration(songs):
    """
    Ortalama sarki suresini hesaplar.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    
    Donus:
        float: Ortalama sure (saniye cinsinden)
    """
    if len(songs) == 0:
        return 0
    return get_total_duration(songs) / len(songs)


def print_playlist(songs):
    """
    Playlisti duzenli bir sekilde ekrana yazdirir.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    """
    print("\n" + "=" * 60)
    print(f"{'🎵 MUZIK CALARLISTESI':^60}")
    print("=" * 60)
    print(f"{'No':<4} {'Sarki Adi':<25} {'Sanatci':<18} {'Sure':>6} {'Dinlenme':>9}")
    print("-" * 60)
    
    for i, sarki in enumerate(songs, start=1):
        # Sureyi dakika:saniye formatina ceviriyoruz
        dakika = sarki["sure"] // 60
        saniye = sarki["sure"] % 60
        sure_str = f"{dakika}:{saniye:02d}"
        
        print(f"{i:<4} {sarki['sarki_adi']:<25} {sarki['sanatci']:<18} {sure_str:>6} {sarki['dinlenme_sayisi']:>9}")
    
    print("=" * 60)


def get_longest_song(songs):
    """
    BONUS: En uzun sarkiyi bulur.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    
    Donus:
        dict: En uzun sarkinin sozlugu
    """
    en_uzun = songs[0]
    for sarki in songs:
        if sarki["sure"] > en_uzun["sure"]:
            en_uzun = sarki
    return en_uzun


def filter_by_artist(songs, sanatci_adi):
    """
    BONUS: Sanatciya gore sarkilari filtreler.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
        sanatci_adi (str): Filtrelenecek sanatci adi
    
    Donus:
        list: Sanatciya ait sarkilarin listesi
    """
    filtreli = []
    for sarki in songs:
        if sarki["sanatci"].lower() == sanatci_adi.lower():
            filtreli.append(sarki)
    return filtreli


def sort_by_plays(songs):
    """
    BONUS: Sarkilari dinlenme sayisina gore azalan sirada siralar.
    
    Parametre:
        songs (list): Sarki bilgilerini iceren sozluk listesi
    
    Donus:
        list: Siralanmis sarki listesi (orijinal listeyi degistirmez)
    """
    return sorted(songs, key=lambda s: s["dinlenme_sayisi"], reverse=True)


def main():
    """
    Ana fonksiyon: En az 5 sarki olusturur ve tum metodlari calistirir.
    """
    
    # -------------------------------------------------------
    # Sarki verileri: her sarki bir sozluk olarak tanimlanir
    # sure -> saniye cinsinden
    # -------------------------------------------------------
    songs = [
        {
            "sarki_adi": "Blinding Lights",
            "sanatci": "The Weeknd",
            "sure": 200,          # 3 dakika 20 saniye
            "dinlenme_sayisi": 3500000
        },
        {
            "sarki_adi": "Shape of You",
            "sanatci": "Ed Sheeran",
            "sure": 234,          # 3 dakika 54 saniye
            "dinlenme_sayisi": 4200000
        },
        {
            "sarki_adi": "Bohemian Rhapsody",
            "sanatci": "Queen",
            "sure": 354,          # 5 dakika 54 saniye
            "dinlenme_sayisi": 1800000
        },
        {
            "sarki_adi": "Stay With Me",
            "sanatci": "Sam Smith",
            "sure": 172,          # 2 dakika 52 saniye
            "dinlenme_sayisi": 2100000
        },
        {
            "sarki_adi": "Bad Guy",
            "sanatci": "Billie Eilish",
            "sure": 194,          # 3 dakika 14 saniye
            "dinlenme_sayisi": 3900000
        },
        {
            "sarki_adi": "Perfect",
            "sanatci": "Ed Sheeran",
            "sure": 263,          # 4 dakika 23 saniye
            "dinlenme_sayisi": 2800000
        },
    ]
    
    # Playlisti yazdir
    print_playlist(songs)
    
    # Toplam sure
    toplam = get_total_duration(songs)
    toplam_dakika = toplam // 60
    toplam_saniye = toplam % 60
    print(f"\n📊 Toplam Sure       : {toplam_dakika} dakika {toplam_saniye} saniye ({toplam} sn)")
    
    # Ortalama sure
    ortalama = get_average_duration(songs)
    ort_dakika = int(ortalama) // 60
    ort_saniye = int(ortalama) % 60
    print(f"📊 Ortalama Sure     : {ort_dakika} dakika {ort_saniye} saniye")
    
    # En cok dinlenen sarki
    en_cok = get_most_played_song(songs)
    print(f"🏆 En Cok Dinlenen   : {en_cok['sarki_adi']} - {en_cok['sanatci']} ({en_cok['dinlenme_sayisi']:,} dinlenme)")
    
    # BONUS: En uzun sarki
    en_uzun = get_longest_song(songs)
    uzun_dakika = en_uzun["sure"] // 60
    uzun_saniye = en_uzun["sure"] % 60
    print(f"⏱️  En Uzun Sarki     : {en_uzun['sarki_adi']} - {en_uzun['sanatci']} ({uzun_dakika}:{uzun_saniye:02d})")
    
    # BONUS: Sanatciya gore filtreleme
    sanatci = "Ed Sheeran"
    filtreli = filter_by_artist(songs, sanatci)
    print(f"\n🎤 {sanatci} Sarkilari:")
    for s in filtreli:
        print(f"   - {s['sarki_adi']}")
    
    # BONUS: Dinlenmeye gore siralama
    sirali = sort_by_plays(songs)
    print("\n🔝 Dinlenmeye Gore Siralama:")
    for i, s in enumerate(sirali, 1):
        print(f"   {i}. {s['sarki_adi']} ({s['dinlenme_sayisi']:,})")
    
    print("\n" + "=" * 60)
    print("Program basariyla tamamlandi!")
    print("=" * 60)


# Programin giris noktasi
if __name__ == "__main__":
    main()
