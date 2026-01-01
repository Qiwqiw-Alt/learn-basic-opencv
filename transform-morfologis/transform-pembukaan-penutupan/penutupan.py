import cv2
import numpy as np 

citra = cv2.imread("transform-morfologis/img/bangun_datar.webp", 0)
citra = cv2.resize(citra, (citra.shape[1] // 2, citra.shape[0] // 2))

ambang, citra = cv2.threshold(citra, 160, 255, cv2.THRESH_BINARY)

citra = 255 - citra
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (7, 7))
penutupan = cv2.morphologyEx(citra, cv2.MORPH_CLOSE, kernel)

hasil = np.vstack((citra, penutupan))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()