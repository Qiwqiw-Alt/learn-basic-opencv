import cv2
import numpy as np

kameraVideo = cv2.VideoCapture(0)
if not kameraVideo.isOpened():
    print("Kamera tidak bisa diakses")
    exit()

while(True):
    #ambil per frame
    ret, kerangkaAsal = kameraVideo.read()

    #konverst ke grayscale
    kerangkaAbuAbu = cv2.cvtColor(kerangkaAsal, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Asal", kerangkaAsal)
    cv2.imshow("Abu abu", kerangkaAbuAbu)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#akhiri
kameraVideo.release()
cv2.destroyAllWindows()