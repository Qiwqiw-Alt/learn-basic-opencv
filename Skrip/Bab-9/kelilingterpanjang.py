# Huruf dengan keliling terpanjang

import cv2
   
# Baca citra biner huruf_bin.png
citra = cv2.imread("huruf_bin.png", 0)

citraBerwarna = cv2.merge((citra, citra, citra))

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
# Cari yang kelilingnya terpanjang
         
for indeks in range(len(kontur)):
    keliling = cv2.arcLength(kontur[indeks], True)
    if indeks == 0:
        posisi = 1
        terpanjang = keliling
    else:
        if keliling > terpanjang:
           posisi = indeks
           terpanjang = keliling        
    
# Proses untuk menghapus objek
for indeks in range(len(kontur)):
    if indeks != posisi:
        cv2.drawContours(citraBerwarna, kontur, 
                         indeks, (0, 0, 0), -1)
    
# Tampilkan hasilnya
cv2.imshow("Hasil", citraBerwarna)
cv2.waitKey()