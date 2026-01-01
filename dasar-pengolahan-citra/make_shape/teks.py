import cv2
import numpy as np

citra = 255 * np.ones((500, 500), np.uint8)

#font = cv2.FONT_HERSHEY_SIMPLEX 
font = cv2.FONT_HERSHEY_SCRIPT_COMPLEX + cv2.FONT_ITALIC

cv2.putText(citra, "Baboon", (0, 250), font, 2, (0, 0, 0), 10)

cv2.imshow("teks", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()