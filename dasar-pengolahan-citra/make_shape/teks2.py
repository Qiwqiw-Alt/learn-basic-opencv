import cv2
import numpy as np

citra = np.zeros((500, 500), np.uint8)

FONT = cv2.FONT_HERSHEY_DUPLEX
SIZE = 2
BOLD = 1

info1, info2 = cv2.getTextSize("goldhill.jpg", FONT, SIZE, BOLD)

posisiX = (500 - info1[0]) // 2
posisiY = (500 - info1[1]) // 2 + info1[1]

print(500, 500, posisiX, posisiY)
print(info1, info2)

cv2.putText(citra, "goldhill.jpg", (posisiX, posisiY), FONT, SIZE, (255, 255, 255), BOLD)
cv2.imshow("Citra", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()