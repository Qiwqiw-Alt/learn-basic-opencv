import cv2
import numpy as np

kameraVideo = cv2.VideoCapture(0)
if not kameraVideo.isOpened():
    print("Kamera tidak bisa diakses")
    exit()

kameraVideo.set(cv2.CAP_PROP_FRAME_HEIGHT, 300)
kameraVideo.set(cv2.CAP_PROP_FRAME_WIDTH, 400)

while(True):
    #ambil per frame
    ret, kerangkaAsal = kameraVideo.read()
    #dicerminkan secara vertikal
    kerangkaAsal = cv2.flip(kerangkaAsal, 1)

    #konverst ke grayscale
    kerangkaAbuAbu = cv2.cvtColor(kerangkaAsal, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Asal", kerangkaAsal)
    cv2.imshow("Abu abu", kerangkaAbuAbu)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#akhiri
kameraVideo.release()
cv2.destroyAllWindows()