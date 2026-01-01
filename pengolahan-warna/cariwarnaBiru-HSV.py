import cv2
import numpy as np

biru = np.uint8([[[255, 0, 0]]])
hsvBiru = cv2.cvtColor(biru, cv2.COLOR_BGR2HSV)

citra = cv2.imread("transform-morfologis/img/bangun_datar-rbg.png")
if not citra is None:
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)

    batasBawah = np.array([hsvBiru[0, 0, 0] - 20, 20, 20])
    batasAtas = np.array([hsvBiru[0, 0, 0] + 20, 255, 255])

    cadar = cv2.inRange(hsv, batasBawah, batasAtas)

    hasil = cv2.bitwise_and(citra, citra, mask= cadar)

    cv2.imshow("Asli", citra)
    cv2.imshow("Cadar", cadar)
    cv2.imshow("Hasil", hasil)
    cv2.waitKey(0)
    cv2.destroyAllWindows()