import cv2
import numpy as np

citra1 = cv2.imread("operasi-dasar-olah-citra/img/jalan_redup-derau-0.1.jpg", 1)
citra2 = cv2.imread("operasi-dasar-olah-citra/img/jalan_redup-derau-gauss-10.jpg", 1)

terfilter1 = cv2.fastNlMeansDenoisingColored(citra1, None, 50, 60)
terfilter2 = cv2.fastNlMeansDenoisingColored(citra2, None, 50,  30)

hasil1 = np.hstack((citra1, terfilter1))
hasil2 = np.hstack((citra2, terfilter2))
hasil = np.vstack((hasil1, hasil2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()