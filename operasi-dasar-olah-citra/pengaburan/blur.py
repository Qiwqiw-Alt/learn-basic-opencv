import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

blur1 = cv2.blur(citra, (5, 5))
blur2 = cv2.blur(citra, (20, 20))

hasil = np.hstack((citra, blur1, blur2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()