import numpy as np
import cv2

pengklasifikasiWajah = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_frontalface_default.xml")
pengklasifikasiMata = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_eye.xml")
citra = cv2.imread("Image/lena.png")

AbuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
dafWajah = pengklasifikasiWajah.detectMultiScale(AbuAbu, scaleFactor= 1.3, minNeighbors= 2)

for(x, y, w, h) in dafWajah:
    cv2.rectangle(citra, (x, y), (x + w, y + h), (255, 0, 0), 5)

    roiAbuAbu = AbuAbu[y: y + h, x : x + w]
    roiWarna = citra[y : y + h, x : x + w]
    dafMata = pengklasifikasiMata.detectMultiScale(roiAbuAbu, scaleFactor= 1.3, minNeighbors= 2)
    for(mx, my, mw, mh) in dafMata:
        cv2.rectangle(roiWarna, (mx, my), (mx + mw, my +  mh), (0, 255, 0), 2)

cv2.imshow("Hasil", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()