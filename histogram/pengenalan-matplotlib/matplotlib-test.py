import cv2
import matplotlib.pyplot as plt

citra = cv2.imread("dasar-pengolahan-citra/img/goldhill-resize-4x.jpg")
histo = cv2.calcHist([citra], [0], None, [256], [0, 256])
plt.plot(histo)

plt.show()