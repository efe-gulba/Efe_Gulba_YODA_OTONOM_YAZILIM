from vehicle import Driver
from controller import Keyboard
import cv2
import numpy as np
import os
import time

import ayarlar
from serit import serit_tespit_et
from surus import SurusKontrol
from tabela import tabela_tespit_et

driver = Driver()
timestep = int(driver.getBasicTimeStep())

keyboard = Keyboard()
keyboard.enable(timestep)

camera = driver.getDevice("camera")
camera.enable(timestep)

lidar = driver.getDevice("lidar")
lidar.enable(timestep)
lidar_cozunurluk = lidar.getHorizontalResolution()

kontrolcu = SurusKontrol()
otonom_mod = True
m_basili = False

# --- VERİ TOPLAMA AYARLARI ---
kayit_klasoru = "veri_seti"
os.makedirs(kayit_klasoru, exist_ok=True)
kayit_aktif = False       # Baslangicta kayit kapali (K ile kapatip acabilirsiniz)
k_basili = False
frame_sayaci = 0
kaydedilen_adet = 0
kayit_araligi = 45   
# -----------------------------

print("Surus Hazir! ('M': Otonom/Manuel, 'K': Veri Kaydi Ac/Kapat)")

yolo_sayac = 0
son_tabelalar = []

while driver.step() != -1:
    tus = keyboard.getKey()
    manuel_hiz = 0.0
    manuel_direksiyon = 0.0
    su_an_m_basili = False
    su_an_k_basili = False

    while tus != -1:
        if tus == ord('M') or tus == ord('m'):
            su_an_m_basili = True
            if not m_basili:
                otonom_mod = not otonom_mod
                print("Otonom Mod:", otonom_mod)
        elif tus == ord('K') or tus == ord('k'):
            su_an_k_basili = True
            if not k_basili:
                kayit_aktif = not kayit_aktif
                print("Veri Kaydi:", "AKTIF" if kayit_aktif else "DURDURULDU")
        elif tus == Keyboard.UP:
            manuel_hiz = 25.0
        elif tus == Keyboard.DOWN:
            driver.setGear(-1)
            manuel_hiz = -10
        elif tus == Keyboard.LEFT:
            manuel_direksiyon = -0.35
        elif tus == Keyboard.RIGHT:
            manuel_direksiyon = 0.35
        tus = keyboard.getKey()
        
    m_basili = su_an_m_basili
    k_basili = su_an_k_basili

    ham_goruntu = camera.getImage()
    if ham_goruntu:
        genislik = camera.getWidth()
        yukseklik = camera.getHeight()
        img = np.frombuffer(ham_goruntu, np.uint8).reshape((yukseklik, genislik, 4))
        bgr_img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        # --- OTOMATİK GÖRÜNTÜ KAYDETME ---
        if kayit_aktif:
            frame_sayaci += 1
            if frame_sayaci % kayit_araligi == 0:
                dosya_adi = f"{kayit_klasoru}/img_{int(time.time() * 1000)}.jpg"
                cv2.imwrite(dosya_adi, bgr_img)
                kaydedilen_adet += 1
                if kaydedilen_adet % 25 == 0:
                    print(f"Toplanan goruntu sayisi: {kaydedilen_adet}")
        # --------------------------------

        hata, kusbakisi_debug = serit_tespit_et(bgr_img)

        yolo_sayac+=1 
        if yolo_sayac % 3 == 0:
            son_tabelalar, tabela_debug = tabela_tespit_et(bgr_img, guven_esigi= 0.60)
            for t in son_tabelalar:
                print(f"Tespit: {t['tabela']} | Guven: %{int(t['guven']*100)}")
        else: 
            tabela_debug = bgr_img

        
        # Lidar verisini oku
        mesafeler = lidar.getRangeImage()

        # Tam önümüzdeki orta bölgeyi al (%35 ile %65 arası)
        baslangic = int(lidar_cozunurluk * 0.42)
        bitis = int(lidar_cozunurluk * 0.58)
        on_bolge = mesafeler[baslangic:bitis]

        gecerli_mesafeler = [m for m in on_bolge if 0.1 < m < 20.0]
        en_yakin_engel = min(gecerli_mesafeler) if gecerli_mesafeler else 99.0

        if otonom_mod:
            if en_yakin_engel < 8:  
                print(f"ENGEL ALGILANDI ({en_yakin_engel:.2f} m) - Duruyor!")
                direksiyon =- 0.35  # Sola kaç (sağa kaçmak için +0.35 yapın)
                hiz = 0.0
                driver.setBrakeIntensity(1.0)
            else:
                driver.setBrakeIntensity(0.0)
                direksiyon = kontrolcu.direksiyon_hesapla(hata)
                hiz = ayarlar.SABIT_HIZ

            driver.setCruisingSpeed(hiz)
            driver.setSteeringAngle(direksiyon)
        else:
            driver.setBrakeIntensity(0.0)
            driver.setCruisingSpeed(manuel_hiz)
            driver.setSteeringAngle(manuel_direksiyon)
            


        cv2.imshow("1. Arac Kamerasi", tabela_debug)
        cv2.imshow("2. Serit Takibi", kusbakisi_debug)
        cv2.waitKey(1)


        