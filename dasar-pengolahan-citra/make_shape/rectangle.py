import cv2
import numpy as np

citra = 255 * np.ones((500, 500), np.uint8)

cv2.rectangle(citra, (64, 64), (128, 128), (123, 34, 99), 10)
cv2.rectangle(citra, (32, 64), (256, 128), (0, 0, 0), cv2.FILLED)

cv2.imshow("Citra", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()