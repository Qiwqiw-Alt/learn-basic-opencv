# Segmentasi dengan Grabcut

import numpy as np
import cv2
from matplotlib import pyplot as plt

citra = cv2.imread("mobil.png")
if citra is None:
    print("Berkas citra tidak ditemukan")         
    exit()
    
plt.subplot(231)
plt.imshow(citra[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title('Citra Asal')

# Koversi ke RGB
rgb = cv2.cvtColor(citra, cv2.COLOR_BGR2RGB)

# Kotak untuk objek yang akan diambil
kotak = (6, 170, 190, 85)

# citra dengan kotak
citraKotak = citra.copy()
cv2.rectangle(citraKotak, (kotak[0], kotak[1]), 
              (kotak[0] + kotak[2], kotak[1] + kotak[3]), 
              (255, 255, 255), 2)

plt.subplot(232)
plt.imshow(citraKotak[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title('Citra berkotak')

# Buat cadar awal
cadar = np.zeros(rgb.shape[:2], np.uint8)

# Buat larik untuk grabCut
modelLB = np.zeros((1, 65), np.float64)
modelLD = np.zeros((1, 65), np.float64)

# Eksekusi grabCut
cv2.grabCut(rgb, cadar, kotak, 
            modelLB, modelLD, 5, 
            cv2.GC_INIT_WITH_RECT)

plt.subplot(233)
plt.imshow(cadar, cmap = "gray")
plt.xticks([]), plt.yticks([])
plt.title('Cadar hasil')

# Buat cadar dengan latar belakang dibuat menjadi 0
#    dan yang lain bernilai 1
cadarAkhir = np.where((cadar == 0) | 
             (cadar == 2), 0, 1).astype('uint8')

plt.subplot(234)
plt.imshow(cadarAkhir, cmap = "gray")
plt.xticks([]), plt.yticks([])
plt.title('Cadar akhir')

# Proses untuk mendapatkan citra tanpa latar belakang
citraAkhir = rgb * cadarAkhir[:, :, np.newaxis]

plt.subplot(235)
plt.imshow(citraAkhir)
plt.xticks([]), plt.yticks([])
plt.title('Citra hasil')
    
plt.show()

