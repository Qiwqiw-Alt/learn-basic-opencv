import cv2
import numpy as np

citra = cv2.imread("pengolahan-warna/img/clown_fish.jpg")
citra = cv2.resize(citra, (citra.shape[1] // 8, citra.shape[0] // 8))

if not citra is None:
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)

    oranyeMuda = np.array([2, 128, 128])
    oranyeTua = np.array([20, 255, 255])

    putihMuda = np.array([0, 0, 160])
    putihTua = np.array([179, 255, 255])

    cadarA = cv2.inRange(hsv, oranyeMuda, oranyeTua)
    cadarB = cv2.inRange(hsv, putihMuda, putihTua)
    cadar = cadarA | cadarB

    hasil = cv2.bitwise_and(citra, citra, mask= cadar)

    cv2.imshow("Asli", citra)
    cv2.imshow("Hasil", hasil)
    cv2.waitKey(0)
    cv2.destroyAllWindows()