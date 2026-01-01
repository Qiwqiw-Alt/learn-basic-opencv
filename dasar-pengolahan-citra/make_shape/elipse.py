import cv2
import numpy as np

citra = np.zeros((500, 500), np.uint8)

cv2.ellipse(citra, (250, 250), (100, 50), 0, 0, 360, (255, 255, 255), 5)

cv2.imshow("Citra", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()