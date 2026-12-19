import os
import cv2
from ultralytics import YOLO

mevcut_dizin = os.path.dirname(os.path.abspath(__file__))
model_yolu = os.path.join(mevcut_dizin, "best.pt")

model = YOLO(model_yolu)

def tabela_tespit_et(bgr_img, guven_esigi=0.70):
    cizilmis_img = bgr_img.copy()
    sonuclar = model(bgr_img, conf=guven_esigi, imgsz=320, verbose=False)
    
    tespitler = []
    
    for r in sonuclar:
        for kutu in r.boxes:
            guven = float(kutu.conf[0])
            sinif_id = int(kutu.cls[0])
            tabela_adi = model.names[sinif_id]
            x1, y1, x2, y2 = map(int, kutu.xyxy[0])
            
            tespitler.append({
                "tabela": tabela_adi,
                "guven": round(guven, 2)
            })
            
            cv2.rectangle(cizilmis_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            etiket = f"{tabela_adi} %{int(guven * 100)}"
            cv2.putText(cizilmis_img, etiket, (x1, max(20, y1 - 8)), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
    return tespitler, cizilmis_img