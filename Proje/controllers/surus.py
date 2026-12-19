import numpy as np
import ayarlar

class SurusKontrol:
    def __init__(self):
        self.onceki_hata = 0.0
        

    def direksiyon_hesapla(self, hata):
        turev = hata - self.onceki_hata
        direksiyon = (ayarlar.KP*hata) + (ayarlar.KD*turev) 
        direksiyon = float(np.clip(direksiyon, -ayarlar.MAX_DIREKSIYON, ayarlar.MAX_DIREKSIYON))
        self.onceki_hata = hata
        return direksiyon