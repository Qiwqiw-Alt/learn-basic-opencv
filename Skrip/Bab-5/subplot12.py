# Satu baris dan dua kolom citra berwarna
#    menggunakan subplot()

import cv2
from matplotlib import pyplot as plt

citra1 = cv2.imread('baboon.png')
citra2 = cv2.imread('lena.png')

# Ubah BGR menjadi RGB
rgb1 = citra1[..., : : -1]
rgb2 = citra2[..., : : -1]

# Tampilkan gambar
plt.subplot(121)
plt.imshow(rgb1)
plt.xticks([]), plt.yticks([])
plt.title('Kolom 1')
 
plt.subplot(122)
plt.imshow(rgb2)
plt.xticks([]), plt.yticks([])
plt.title('Kolom 2')

plt.show()
    
    