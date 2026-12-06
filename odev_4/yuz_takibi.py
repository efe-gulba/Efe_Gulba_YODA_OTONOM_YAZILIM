import cv2 as cv
import time
from collections import deque



def yuz_tespit(gri_goruntu, yuz_algilayici):
    
    yuzler = yuz_algilayici.detectMultiScale(gri_goruntu, scaleFactor = 1.1, minNeighbors = 5, minSize = (30, 30))

    if len(yuzler)>0:

        en_buyuk = max(yuzler, key = lambda yuz: yuz[2]*yuz[3])
        return en_buyuk

def merkez_hesap(x, y, w, h):
    
    merkez_x = int(x + w // 2)
    merkez_y = int(y + h // 2)

    return merkez_x, merkez_y

def bilgi_yaz(goruntu, merkez, sure, fps):
    #640 360
    cv.putText(goruntu, f"Merkez: {merkez}", (10,330), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2) 
    cv.putText(goruntu, f"Fps: {fps:.1f}", (10,310), cv.FONT_HERSHEY_SIMPLEX , 0.7 , (255,0,0), 2 )
    cv.putText(goruntu, f"Zaman: {sure:.1f}" , (10,350), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0,0,255), 2)

def hareket_izi(goruntu, merkezler):
    for i in range(len(merkezler)):
        cv.line(goruntu, merkezler[i-1], merkezler[i], (255,0,0), 2)


video = cv.VideoCapture("4video.mp4")


if not video.isOpened():
    print("Hata! Video acilmadi.")
else:
    yuz_algilama = cv.CascadeClassifier (cv.data.haarcascades + "haarcascade_frontalface_default.xml")
    baslangic_zaman = None  
    merkezler = deque(maxlen = 60)


while True:
    
    basarili, goruntu = video.read()
    video_zamani = video.get(cv.CAP_PROP_POS_MSEC)/1000

    if not basarili:
        print("HATA!")
        break

    gri_goruntu = cv.cvtColor(goruntu , cv.COLOR_BGR2GRAY)

    yuz = yuz_tespit(gri_goruntu, yuz_algilama)

    simdiki_zaman = time.time()

    fps = video.get(cv.CAP_PROP_FPS)

    if yuz is not None:

        x, y, w, h = yuz

        cv.rectangle(goruntu, (x,y), (x+w,y+h), (0,255,0), 2)

        merkez = merkez_hesap(x, y, w, h)

        merkezler.append(merkez)

    if yuz is not None:
        baslangic_zaman = video_zamani
        sure = baslangic_zaman
        bilgi_yaz(goruntu, merkez, sure, fps)
        hareket_izi(goruntu, merkezler)
    else:
        baslangic_zaman = None
        merkezler.clear()

    cv.imshow("Yuz takibi", goruntu)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break



video.release()
cv.destroyAllWindows()
