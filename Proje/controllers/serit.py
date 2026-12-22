import cv2
import numpy as np
import ayarlar

def serit_tespit_et(bgr_img):
    h, w, _ = bgr_img.shape

    
    if w < 300:
        bgr_img = cv2.resize(bgr_img, (320, 240))
        h, w, _ = bgr_img.shape

    
    yol_bolgesi = bgr_img[int(h*0.65):, :]
    yh, yw, _ = yol_bolgesi.shape

    gri = cv2.cvtColor(yol_bolgesi, cv2.COLOR_BGR2GRAY)
    
    # En parlak pikselleri (beyaz şeritleri) otomatik yakala
    max_parlaklik = np.max(gri)
    esik = max(80, int(max_parlaklik * 0.75))
    _, beyaz_maske = cv2.threshold(gri, esik, 255, cv2.THRESH_BINARY)
    
    maske_bgr = cv2.cvtColor(beyaz_maske, cv2.COLOR_GRAY2BGR)

    # Histogram ile sol ve sağ şeridin X konumunu bul
    histogram = np.sum(beyaz_maske, axis=0)
    orta_x = (yw // 2) - 40
    
    sol_x = np.argmax(histogram[:orta_x])
    sag_x = np.argmax(histogram[orta_x:]) + orta_x

    sol_var = histogram[sol_x] > 255
    sag_var = histogram[sag_x] > 255

    if sol_var and sag_var:
        serit_merkezi = (sol_x + sag_x) // 2
    elif sol_var:
        serit_merkezi = sol_x + int(yw * 0.25)
    elif sag_var:
        serit_merkezi = sag_x - int(yw * 0.25)
    else:
        serit_merkezi = orta_x

    hata = serit_merkezi - orta_x

    # Görselleştirme
    cv2.line(maske_bgr, (orta_x, yh), (orta_x, 0), (255, 0, 0), 2)
    cv2.line(maske_bgr, (serit_merkezi, yh), (serit_merkezi, 0), (0, 255, 0), 3)

    if sol_var:
        cv2.circle(maske_bgr, (sol_x, yh // 2), 6, (0, 0, 255), -1)
    if sag_var:
        cv2.circle(maske_bgr, (sag_x, yh // 2), 6, (0, 0, 255), -1)

    cv2.putText(maske_bgr, f"Sapma: {hata} px", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    debug_img = np.vstack((yol_bolgesi, maske_bgr))
    return hata, debug_img