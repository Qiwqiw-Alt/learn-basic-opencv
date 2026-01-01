import cv2
import numpy as np
from matplotlib import pyplot as plt

citra = cv2.imread("Image/coins.jpg")
citra = cv2.resize(citra, (citra.shape[1] // 12, citra.shape[0] // 12))
if citra is None:
    print("Berkas citra tidak ditemukan")
    exit()

abuAbu = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)
ambang, citraBiner = cv2.threshold(abuAbu, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

#Hapus derau
kernel = np.ones((3, 3), np.uint8)
pembukaan = cv2.morphologyEx(citraBiner, cv2.MORPH_OPEN, kernel, iterations= 2)

#untuk memastikan daerah latar belakang
bg = cv2.dilate(pembukaan, kernel, iterations= 2)

#untuk mendapatkan daerah latar depan
transformJarak = cv2.distanceTransform(pembukaan, cv2.DIST_L2, cv2.DIST_MASK_5)
ambang, fg = cv2.threshold(transformJarak, 0.7 * transformJarak.max(), 255, cv2.THRESH_BINARY)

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

#Beri tanda batas pada citra asal
citra[penanda == -1] = [255, 0, 0]

tinggi, lebar = citra.shape[:2]

for i in range(1, jumObjek):
    cadar = np.zeros((tinggi, lebar), np.uint8)
    cadar[penanda == i + 1] = 1
    objek = citra * cadar[:, :, np.newaxis]
    objek = objek[..., : : -1]

    plt.subplot(3, 10, i)
    plt.imshow(objek)
    plt.xticks([]), plt.yticks([])
    plt.title(i)

plt.show()