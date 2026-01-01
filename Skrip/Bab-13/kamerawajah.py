# Deteksi wajah secara terus menerus
#     berdasarkan citra hasil dari kamera

import cv2
import numpy as np

# Detektor wajah
pengklasifikasiWajah = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml")
    
# Objek VideoCapture
objVideo = cv2.VideoCapture(0)
if not objVideo.isOpened():
    print("Kamera tidak dapat diakses")
    exit()

tombolQDitekan = False
while (tombolQDitekan == False):
    # Ambil per kerangka
    ret, kerangka = objVideo.read()
    
    if ret == True:
        abuAbu = cv2.cvtColor(kerangka, 
                              cv2.COLOR_BGR2GRAY)
        dafWajah = pengklasifikasiWajah.detectMultiScale(
            abuAbu, scaleFactor = 1.3, minNeighbors = 2)
    
        for (x, y, w ,h) in dafWajah:
            cv2.rectangle(kerangka, (x, y), (x + w, y + h), 
                         (255, 0, 0), 2)
    
        cv2.imshow('Hasil', kerangka)
    
        if cv2.waitKey(1) & 0xFF == ord("q"):
           tombolQDitekan = True
           break
    else:
        break    

# Akhiri
objVideo.release()
cv2.destroyAllWindows()