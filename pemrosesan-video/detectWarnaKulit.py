import cv2
import numpy as np

objVideo = cv2.VideoCapture(0)
if not objVideo.isOpened():
    print("Kamera tidak dapat diakses")
    exit()

tombolQDitekan = False
while (tombolQDitekan == False):
    ret, frame = objVideo.read()

    if ret == True:
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        batasBawah = np.array([0, 50, 70])
        batasAtas = np.array([20, 230, 255])

        hasil = cv2.inRange(hsv, batasBawah, batasAtas)

        cv2.imshow("Hasil", hasil)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            tombolQDitekan = True
            break
    else:
        break

#akhiri
objVideo.release()
cv2.destroyAllWindows()