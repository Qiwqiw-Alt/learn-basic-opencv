import cv2
import matplotlib.pyplot as plt

citra = cv2.imread("dasar-pengolahan-citra/img/goldhill-resize-4x.jpg")

if len(citra.shape) > 2:
    nkali = 3
else:
    nkali = 1

warna = ('b', 'g', 'r')
for kanal in range(nkali):
    histo = cv2.calcHist([citra], [kanal], None, [256], [0, 256])
    plt.plot(histo, color = warna[kanal])

plt.title("Histogram goldhill.jpg")
plt.show()