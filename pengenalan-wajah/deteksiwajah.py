import cv2
import numpy as np

pengklasifikasiWajah = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_frontalface_default.xml")
citra = cv2.imread("Image/lena.png")
AbuABu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
dafWajah = pengklasifikasiWajah.detectMultiScale(AbuABu, scaleFactor= 1.1, minNeighbors= 2)

print(f"Jumlah wajah yang terdeteksi: {len(dafWajah)}")

for (x, y, w, h) in dafWajah:
    cv2.rectangle(citra, (x, y), (x + w, y + h), (255, 0, 0), 5)

cv2.imshow("Citra", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()