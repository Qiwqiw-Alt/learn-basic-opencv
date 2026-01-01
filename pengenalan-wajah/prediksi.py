import os
import cv2
import numpy as np

pengenalanWajah = cv2.face.LBPHFaceRecognizer_create()
detektor = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_frontalface_default.xml")

def prediksiWajah(namaBerkas):
    citra = cv2.imread("pengenalan-wajah/att_faces/" + namaBerkas)

    if citra is None:
        print("Tidak dapat membaca berkas citra")
        exit()
    
    abuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
    daftarWajah = detektor.detectMultiScale(abuAbu, scaleFactor= 1.3, minNeighbors= 5)

    if daftarWajah is None:
        print("Wajah tidak terdeteksi")
        exit()
    
    for (x, y, w, h) in daftarWajah:
        cv2.rectangle(citra, (x, y), (x + w, y + h), (255, 0, 0), 5)
        wajah = abuAbu[y : y + h, x : x + w]
        labelId, konfiden = pengenalanWajah.predict(wajah)
        if konfiden < 500:
            cv2.putText(citra, "(%s) %.0f" % (labelId, konfiden), (x , y - 2), cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 0))
        else:
            cv2.putText(citra, "Entahlah", (x, y - 2), cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 9))

    cv2.imshow("Hasil", citra)
    cv2.waitKey(0)

#program utama
pengenalanWajah.read("pengenalan-wajah/model/pelatihan-fix.yml")
prediksiWajah("s15/8.pgm")
prediksiWajah("s40/8.pgm")
prediksiWajah("s12/8.pgm")
prediksiWajah("s21/8.pgm")
prediksiWajah("Image/lena.png")