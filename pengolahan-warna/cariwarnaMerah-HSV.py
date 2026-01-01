import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/bangun_datar-rbg.png")
if not citra is None:
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)

    batasBawahA = np.array([159 , 20, 20])
    batasAtasA = np.array([179, 255, 255])

    batasBawahB = np.array([0 , 20, 20])
    batasAtasB = np.array([20, 255, 255])

    cadarA = cv2.inRange(hsv, batasBawahA, batasAtasA)
    cadarB = cv2.inRange(hsv, batasBawahB, batasAtasB)
    cadar = cadarA | cadarB

    hasil = cv2.bitwise_and(citra, citra, mask= cadar)

    cv2.imshow("Asli", citra)
    cv2.imshow("Cadar", cadar)
    cv2.imshow("Hasil", hasil)
    cv2.waitKey(0)
    cv2.destroyAllWindows()