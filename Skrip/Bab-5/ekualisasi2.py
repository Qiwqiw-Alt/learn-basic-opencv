# Ekualisasi histogram

import cv2
import numpy as np
from matplotlib import pyplot as plt

citra = cv2.imread('gembala.png', 0)
ekual = cv2.equalizeHist(citra)      
     
# Tampilkan gambar asal dan hasil
plt.subplot(121)
plt.imshow(citra, cmap = plt.get_cmap('gray'))
plt.xticks([]), plt.yticks([])
plt.title('Citra semula')
 
plt.subplot(122)
plt.imshow(ekual, cmap = plt.get_cmap('gray')) 
                  
plt.xticks([]), plt.yticks([])
plt.title('Citra hasil')

plt.show()
    
    