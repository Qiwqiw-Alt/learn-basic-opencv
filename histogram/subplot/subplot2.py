import cv2
from matplotlib import pyplot as plt

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg", 0)
ekual = cv2.equalizeHist(citra)

plt.subplot(121)
plt.imshow(citra, cmap= plt.get_cmap("gray"), vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("Citra awal")

plt.subplot(122)
plt.imshow(ekual, cmap= plt.get_cmap("gray"),  vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("Citra ekual")

plt.show()