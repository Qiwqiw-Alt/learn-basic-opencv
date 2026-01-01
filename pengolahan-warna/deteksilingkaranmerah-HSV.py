import cv2
import numpy as np

citra = cv2.imread("transform-morfologis/img/bangun_datar-rbg.png")
if not citra is None:
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)

    #biru
    batasBawah = np.array([100, 20, 20])
    batasAtas = np.array([140, 255, 255])
    cadar = cv2.inRange(hsv, batasBawah, batasAtas)
    hasil = cv2.bitwise_and(citra, citra, mask= cadar)

    #merah
    # batasBawahA = np.array([159 , 20, 20])
    # batasAtasA = np.array([179, 255, 255])

    # batasBawahB = np.array([0 , 20, 20])
    # batasAtasB = np.array([20, 255, 255])

    # cadarA = cv2.inRange(hsv, batasBawahA, batasAtasA)
    # cadarB = cv2.inRange(hsv, batasBawahB, batasAtasB)
    # cadar = cadarA | cadarB

    cadar = cv2.GaussianBlur(cadar, (5, 5), 0)

    daflingkaran = cv2.HoughCircles(cadar, cv2.HOUGH_GRADIENT, 1, 20, param1= 50, param2= 30, minRadius= 0, maxRadius= 0)
    if daflingkaran is None:
        print("Tidak ada lingkaran terdeteksi")
        exit()

    daflingkaran = np.uint16(np.around(daflingkaran))

    for (x, y, r) in daflingkaran[0, : ]:
        cv2.circle(citra, (x, y), r, (255, 255, 0), 2)
        cv2.circle(citra, (x, y), 3, (255, 255, 255), -1)

    cv2.imshow("Lingkaran merah", citra)
    cv2.waitKey(0)
    cv2.destroyAllWindows()