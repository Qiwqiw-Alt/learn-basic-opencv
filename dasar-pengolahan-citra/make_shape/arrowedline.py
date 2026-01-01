import cv2
import numpy as np

citra = np.zeros((250, 250), np.uint8)
xMid = citra.shape[1] // 2
yMid = citra.shape[0] // 2

cv2.arrowedLine(citra, (xMid, 0), (xMid, citra.shape[0] - 1), [128, 128, 128], 5)
cv2.arrowedLine(citra, (0, yMid), (citra.shape[1] - 1, yMid), [128, 128, 128], 5)

cv2.imshow("Citra: ", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()