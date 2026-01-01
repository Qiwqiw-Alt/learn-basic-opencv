import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

blur1 = cv2.GaussianBlur(citra, (5, 5), 0)
blur2 = cv2.GaussianBlur(citra, (45, 45), 0)

hasil = np.hstack((citra, blur1, blur2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()