# Seleksi ukuran huruf

import cv2
   
# Baca citra biner huruf_bin.png
citra = cv2.imread("huruf_bin.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
# Tandai yang TIDAK terlalu besar atau terlalu kecil
minKontur = 100
maxKontur = 400
         
for indeks in range(len(kontur)):
    panjangKontur = len(kontur[indeks])
    if (panjangKontur >= minKontur) and\
       (panjangKontur <= maxKontur):
        cv2.drawContours(citraBerwarna, kontur, indeks, 
                 (255, 255, 0), 3)

# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()