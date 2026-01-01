import cv2
import numpy as np

kameraVideo = cv2.VideoCapture(0)
if not kameraVideo.isOpened():
    print("Kamera tidak bisa diakses")
    exit()

while(True):
    #ambil per frame
    ret, kerangkaAsal = kameraVideo.read()
    #dicerminkan secara vertikal
    kerangkaAsal = cv2.flip(kerangkaAsal, 1)

    #konverst ke grayscale
    kerangkaAbuAbu = cv2.cvtColor(kerangkaAsal, cv2.COLOR_BGR2GRAY)
    fps = kameraVideo.get(cv2.CAP_PROP_FPS)
    fps_text = f"FPS: {fps:.2f}"

    cv2.putText(kerangkaAsal, fps_text, (10, 30),cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 9))
    cv2.putText(kerangkaAbuAbu, fps_text, (10, 30),cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 9))
    

    cv2.imshow("Asal", kerangkaAsal)
    cv2.imshow("Abu abu", kerangkaAbuAbu)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#akhiri
kameraVideo.release()
cv2.destroyAllWindows()