# Pemrosesan koin
#
#    Adaptasi contoh di OpenCV
#    dengan menampilkan secara visual
#    hasil setiap langkah

import numpy as np
import cv2
from matplotlib import pyplot as plt

citra = cv2.imread("coins.jpg")
if citra is None:
    print("Berkas citra tidak ditemukan")         
    exit()
    
plt.subplot(241)
plt.imshow(citra[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title('Citra Asal')
    
abuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
ambang, citraBiner = cv2.threshold(abuAbu, 0, 255, 
         cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

plt.subplot(242)
plt.imshow(citraBiner, cmap = "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title('Citra Biner')

# Hapus derau
kernel = np.ones((3, 3), np.uint8)
pembukaan = cv2.morphologyEx(citraBiner,
    cv2.MORPH_OPEN, kernel, iterations = 2)

plt.subplot(243)
plt.imshow(pembukaan, cmap = "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title('Pembukaan')

# Untuk memastikan daerah latar belakang
latarBelakang = cv2.dilate(pembukaan, kernel, iterations = 2)

plt.subplot(244)
plt.imshow(latarBelakang, cmap = "gray",vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title('Latar Belakang')

# Untuk mendapatkan daerah latar depan
transformJarak = cv2.distanceTransform(pembukaan, 
                                cv2.DIST_L2, cv2.DIST_MASK_5)
ambang, latarDepan = cv2.threshold(transformJarak,
   0.7 * transformJarak.max(), 255, cv2.THRESH_BINARY)

plt.subplot(245)
plt.imshow(latarDepan, cmap = "gray",vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title('Latar Depan')

# Untuk mendapatkan area yang tidak dikenal
latarDepan = np.uint8(latarDepan)
daerahTakBertuan = cv2.subtract(latarBelakang, latarDepan)

plt.subplot(246)
plt.imshow(daerahTakBertuan, cmap = "jet")
plt.xticks([]), plt.yticks([])
plt.title('Tak Bertuan')

# ----- Pelabelan pada penanda
jumObjek, penanda = cv2.connectedComponents(latarDepan)
print("Jumlah koin:", jumObjek - 1)

# Tambahkan 1 untuk semua penanda 
#    supaya label untuk latar belakang berupa 1
penanda = penanda + 1

# Ubah penanda pada daerah tak bertuan dengan 0
penanda[daerahTakBertuan == 255] = 0

# ----- Penerapan watershed
penanda = cv2.watershed(citra, penanda)

plt.subplot(247)
plt.imshow(penanda, cmap = "jet")
plt.xticks([]), plt.yticks([])
plt.title('Penanda')

# Beri tanda batas pada citra asal
citra[penanda == -1] = [255, 0, 0]

plt.subplot(248)
plt.imshow(citra[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title('Hasil Akhir')
plt.show()

