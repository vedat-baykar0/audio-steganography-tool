import wave
import os

def mesaj_cikar(dosya_adi):
    # Dosyanın olduğu klasörü bul
    mevcut_dizin = os.path.dirname(os.path.abspath(__file__))
    tam_yol = os.path.join(mevcut_dizin, dosya_adi)
    
    try:
        # Gizli mesaj içeren ses dosyasını okuyoruz
        ses = wave.open(tam_yol, 'rb')
        kareler = bytearray(list(ses.readframes(ses.getnframes())))
        
        # 1. Sesin içindeki tüm bitleri dolaşıp sadece "son bitleri" alıyoruz (LSB yöntemi)
        cikan_bitler = [str(kare & 1) for kare in kareler]
        
        # 2. Çıkan bitleri yan yana getirip uzun bir metin yapıyoruz
        bit_dizisi = "".join(cikan_bitler)
        
        # 3. Bu 0 ve 1'leri 8'er 8'er bölüp harflere çeviriyoruz
        gizli_mesaj = ""
        for i in range(0, len(bit_dizisi), 8):
            harf_bitleri = bit_dizisi[i:i+8]
            harf = chr(int(harf_bitleri, 2))
            gizli_mesaj += harf
            
            # Mesajı gömerken sonuna koyduğumuz "###" işaretini görünce duruyoruz
            if gizli_mesaj[-3:] == "###":
                break
                
        # "###" işaretini silip asıl mesajı ekrana basıyoruz
        asil_mesaj = gizli_mesaj[:-3]
        print("\n" + "="*40)
        print("🕵️‍♂️ GİZLİ MESAJ BULUNDU!")
        print("="*40)
        print(f"Mesaj: {asil_mesaj}")
        print("="*40 + "\n")
        
        ses.close()
        
    except FileNotFoundError:
        print(f"HATA: '{dosya_adi}' bulunamadı. Lütfen klasörü kontrol et.")

# KODU ÇALIŞTIR
# İçinde şifre olan dosyanın adını veriyoruz
mesaj_cikar("gizli_ses.wav")