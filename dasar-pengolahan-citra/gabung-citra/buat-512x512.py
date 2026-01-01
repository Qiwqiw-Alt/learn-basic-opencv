import cv2
import numpy as np

citra = np.zeros((512, 512, 3), np.uint8)

bGirl = cv2.imread("img/bGirl-resize-4x.jpg", -1)
jumBaris = bGirl.shape[0]
jumKolom = bGirl.shape[1]

citra[0:jumBaris, 0:jumKolom, :] = bGirl[:, :, 0:3]
cv2.imshow("Hasil", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()