import cv2
import numpy as np
from matplotlib import pyplot as plt

citra = cv2.imread("Image/coins.jpg")
citra = cv2.resize(citra, (citra.shape[1] // 12, citra.shape[0] // 12))
if citra is None:
    print("Berkas citra tidak ditemukan")
    exit()

plt.subplot(241)
plt.imshow(citra[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title('Citra Asal')

abuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
ambang, citraBiner = cv2.threshold(abuAbu, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

plt.subplot(242)
plt.imshow(citraBiner, cmap= "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("CItra Biner")

#Hapus derau
kernel = np.ones((3, 3), np.uint8)
pembukaan = cv2.morphologyEx(citraBiner, cv2.MORPH_OPEN, kernel, iterations= 2)

plt.subplot(243)
plt.imshow(pembukaan, cmap= "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("Pembukaan")

#untuk memastikan daerah latar belakang
bg = cv2.dilate(pembukaan, kernel, iterations= 2)

plt.subplot(244)
plt.imshow(bg, cmap= "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("Latar Belakang")

#untuk mendapatkan daerah latar depan
transformJarak = cv2.distanceTransform(pembukaan, cv2.DIST_L2, cv2.DIST_MASK_5)
ambang, fg = cv2.threshold(transformJarak, 0.7 * transformJarak.max(), 255, cv2.THRESH_BINARY)

plt.subplot(245)
plt.imshow(fg, cmap= "gray", vmin = 0, vmax = 255)
plt.xticks([]), plt.yticks([])
plt.title("Latar Depan")

#untuk mendapatkan area tidak dikenal
fg = np.uint8(fg)
daerahTakBertuan = cv2.subtract(bg, fg)

plt.subplot(246)
plt.imshow(daerahTakBertuan, cmap= "jet")
plt.xticks([]), plt.yticks([])
plt.title("Tak Bertuan")

#pelabelan pada penanda
jumObjek, penanda = cv2.connectedComponents(fg)
print(f"Jumlah koin: {jumObjek - 1}")

#tambahkan 1 untuk semua penanda supaya label untuk latar belakang berupa 1
penanda += 1

#ubah penanda pada daerah tak bertujuan dengan 0
penanda[daerahTakBertuan == 255] = 0

#penarapan watershed
penanda = cv2.watershed(citra, penanda)
plt.subplot(247)
plt.imshow(penanda, cmap= "jet")
plt.xticks([]), plt.yticks([])
plt.title("Penanda")

#Beri tanda batas pada citra asal
citra[penanda == -1] = [255, 0, 0]
plt.subplot(248)
plt.imshow(citra[..., : : -1])
plt.xticks([]), plt.yticks([])
plt.title("Hasil akhir")

plt.show()