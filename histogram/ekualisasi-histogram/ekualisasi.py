import matplotlib.pyplot as plt
import cv2
import numpy as np

citra = cv2.imread("histogram\img/jalan_redup-resize-4x.jpg", 0)
ekual = cv2.equalizeHist(citra)
hasil = np.hstack((citra, ekual))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()