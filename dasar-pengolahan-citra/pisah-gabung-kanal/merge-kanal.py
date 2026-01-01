import cv2
import numpy as np

citra = cv2.imread("img/goldhill.jpg", 1)
citra = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

nol = np.zeros((citra.shape[0], citra.shape[1]), np.uint8)

biru, hijau, merah = cv2.split(citra)
citraB = cv2.merge((biru, nol , nol))
citraG = cv2.merge((nol, hijau, nol))
citraR = cv2.merge((nol, nol, merah))

cv2.imshow("Kanal biru", citraB)
cv2.imshow("Kanal hijau", citraG)
cv2.imshow("Kanal merah", citraR)

cv2.waitKey(0)
cv2.destroyAllWindows()