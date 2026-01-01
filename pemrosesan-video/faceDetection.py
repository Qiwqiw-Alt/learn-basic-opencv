import cv2
import numpy as np

pengklasifikasiwajah = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_frontalface_default.xml")

kameraLaptop = cv2.VideoCapture(0)

if not kameraLaptop.isOpened():
    print("Kamera tidak bisa diakses")
    exit()

tombolQDitekan = False
while(tombolQDitekan == False):
    ret, frame = kameraLaptop.read()
    frame = cv2.flip(frame, 1)

    if ret == True:
        abuAbu = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        dafWajah = pengklasifikasiwajah.detectMultiScale(abuAbu, scaleFactor= 1.3, minNeighbors= 2)

        fps = kameraLaptop.get(cv2.CAP_PROP_FPS)
        fps_txt = f"FPS: {fps:.2f}"
        cv2.putText(frame, fps_txt, (10, 30), cv2.FONT_HERSHEY_PLAIN, 1, (0, 255, 9))

        for (x, y, w, h) in dafWajah:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 5)

        cv2.imshow("Hasil", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            tombolQDitekan = True
            break
    else:
        break

#akhiri
kameraLaptop.release()
cv2.destroyAllWindows()