import cv2
import matplotlib.pyplot as plt

citra = cv2.imread("dasar-pengolahan-citra/img/goldhill-resize-4x.jpg")
x = plt.hist(citra[:, :, 0].ravel(), 256, [0, 256])
plt.show()                                                 