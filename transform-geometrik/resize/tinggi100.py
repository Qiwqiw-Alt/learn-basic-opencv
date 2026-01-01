import cv2

citra = cv2.imread("histogram/img/jalan_redup.jpg")

rasio = citra.shape[1] / citra.shape[0]
tinggiBaris = 100

hasil = cv2.resize(citra,(int(rasio * tinggiBaris), tinggiBaris))

cv2.imshow("Aseli", citra)
cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()