import wave
import os

def mesaj_gom(dosya_adi, gizli_mesaj, cikis_adi):
    # Dosyaların olduğu klasörü tam olarak buluyoruz
    mevcut_dizin = os.path.dirname(os.path.abspath(__file__))
    tam_yol_giris = os.path.join(mevcut_dizin, dosya_adi)
    tam_yol_cikis = os.path.join(mevcut_dizin, cikis_adi)
    
    try:
        # 1. Orijinal sesi okuyoruz
        ses = wave.open(tam_yol_giris, 'rb')
        parametreler = ses.getparams()
        
        # Ses dalgalarını değiştirilebilir bir listeye (bytearray) çeviriyoruz
        kareler = bytearray(list(ses.readframes(ses.getnframes())))
        
        # 2. Mesajın sonuna "###" ekliyoruz ki geri okurken mesajın nerede bittiğini anlayalım
        gizli_mesaj = gizli_mesaj + "###"
        
        # Mesajdaki her harfi bilgisayar diline (0 ve 1'lere) çeviriyoruz
        bit_dizisi = ''.join(format(ord(harf), '08b') for harf in gizli_mesaj)
        
        if len(bit_dizisi) > len(kareler):
            print("Hata: Mesaj bu ses dosyası için çok uzun!")
            return

        # 3. Mesajı sesin içine gizliyoruz (LSB Yöntemi)
        for i in range(len(bit_dizisi)):
            # Sesin orijinal verisini çok minik değiştirip mesajımızın bitlerini (0 veya 1) ekliyoruz
            kareler[i] = (kareler[i] & 254) | int(bit_dizisi[i])
        
        # 4. Yeni ses dosyasını (içinde mesaj olan dosyayı) kaydediyoruz
        yeni_ses = wave.open(tam_yol_cikis, 'wb')
        yeni_ses.setparams(parametreler)
        yeni_ses.writeframes(kareler)
        
        yeni_ses.close()
        ses.close()
        print(f"BAŞARILI! Gizli mesaj '{cikis_adi}' adlı yeni dosyaya saklandı.")
        
    except FileNotFoundError:
        print(f"HATA: '{dosya_adi}' bulunamadı. Aynı klasörde olduklarına emin ol.")

# ÇALIŞTIRMA BÖLÜMÜ
# Saklanacak gizli mesajı belirliyoruz
mesaj = "Halic Universitesi Yazilim Muhendisligi - Siber Guvenlik Testi"

# Kodu çalıştırıyoruz
mesaj_gom("orijinal.wav", mesaj, "gizli_ses.wav")