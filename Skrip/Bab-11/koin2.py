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
    
abuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
ambang, citraBiner = cv2.threshold(abuAbu, 0, 255, 
         cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# Hapus derau
kernel = np.ones((3, 3), np.uint8)
pembukaan = cv2.morphologyEx(citraBiner,
    cv2.MORPH_OPEN, kernel, iterations = 2)

# Untuk memastikan daerah latar belakang
latarBelakang = cv2.dilate(pembukaan, kernel, iterations = 2)

# Untuk mendapatkan daerah latar depan
transformJarak = cv2.distanceTransform(pembukaan, 
                                cv2.DIST_L2, cv2.DIST_MASK_5)
ambang, latarDepan = cv2.threshold(transformJarak,
   0.7 * transformJarak.max(), 255, cv2.THRESH_BINARY)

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

# Beri tanda batas pada citra asal
citra[penanda == -1] = [255, 0, 0]

# ------------------------------------------
tinggi, lebar = citra.shape[:2]

for indeks in range(1, jumObjek):
    cadar = np.zeros((tinggi, lebar), np.uint8) 
    cadar[penanda == indeks + 1] = 1
    objek =  citra * cadar[:, :, np.newaxis]
    objek = objek[..., : : -1]
   
    plt.subplot(3, 10, indeks)
    plt.imshow(objek)
    plt.xticks([]), plt.yticks([])
    plt.title(indeks)
  
plt.show()  

