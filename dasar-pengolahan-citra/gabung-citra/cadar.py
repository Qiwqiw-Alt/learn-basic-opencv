import cv2
import numpy as np

citra = np.zeros((512, 512, 3), np.uint8)
alfa = np.zeros((512, 512), np.uint8)

#butuh gambar 4 channel, yang ini masih 4 channel, skip dulu
bGirl = cv2.imread("img/bGirl-resize-4x.jpg", -1)
jumBaris = bGirl.shape[0]
jumKolom = bGirl.shape[1]

citra[0:jumBaris, 0:jumKolom, :] = bGirl[:, :, 0:3]
alfa[0:jumBaris, 0:jumKolom] = bGirl[:, :, 3]
cadar = cv2.merge((alfa, alfa, alfa))
kebalikan = cv2.bitwise_not(cadar)

cv2.imshow("Cadar", cadar)
cv2.imshow("Kebalikan", kebalikan)

goldhill = cv2.imread("img/goldhill-resize-4x.jpg")

hasil_and = cv2.bitwise_and(goldhill, kebalikan)
cv2.imshow("Hasil", hasil_and)
print(hasil_and.shape)

hasil_add = cv2.add(hasil_and, citra)
cv2.imshow("Hasil add", hasil_add)

cv2.waitKey(0)
cv2.destroyAllWindows()