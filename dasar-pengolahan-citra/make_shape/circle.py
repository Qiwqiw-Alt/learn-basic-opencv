import cv2
import numpy as np

citra1 = np.zeros((250, 250), np.uint8)
citra2 = citra1.copy()

cv2.circle(citra1, (125, 125), 20, (255, 0, 0), 5)
cv2.circle(citra2, (125, 125), 50, (128, 255, 64), cv2.FILLED)

cv2.imshow("Citra1", citra1)
cv2.imshow("Citra2", citra2)

cv2.waitKey(0)
cv2.destroyAllWindows()