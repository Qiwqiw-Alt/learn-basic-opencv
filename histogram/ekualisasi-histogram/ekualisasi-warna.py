import matplotlib.pyplot as plt
import cv2
import numpy as np

citra = cv2.imread("histogram\img/jalan_redup-resize-4x.jpg")
citra_lab = cv2.cvtColor(citra, cv2.COLOR_BGR2LAB)

kanalLab = list(cv2.split(citra_lab))
kanalLab[0] = cv2.equalizeHist(kanalLab[0])

citra_lab = cv2.merge(kanalLab)

bgr = cv2.cvtColor(citra_lab, cv2.COLOR_LAB2BGR)
hasil = np.hstack((citra, bgr))

cv2.imshow("hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()