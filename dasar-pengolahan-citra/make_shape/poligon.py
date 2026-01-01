import cv2
import numpy as np

citra1 = 255 * np.ones((500, 500), np.uint8)
citra2 = 255 * np.ones((500, 500), np.uint8)

titik1 = np.array([[10, 128], [200, 10], [180, 120], [240, 240]], np.int32)
titik2 = np.array([[40, 128], [230, 10], [210, 120], [270, 240]], np.int32)

cv2.polylines(citra1, [titik1], True, (0, 0, 0), 3)
cv2.fillPoly(citra2, [titik2], (0, 0, 0))

cv2.imshow("Citra1", citra1)
cv2.imshow("Citra2", citra2)

cv2.waitKey()
cv2.destroyAllWindows()