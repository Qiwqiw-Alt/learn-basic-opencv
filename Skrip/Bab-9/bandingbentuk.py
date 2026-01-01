# Pembandingan dua bentuk gambar

import cv2
   
# Baca citra biner 
guppi1 = cv2.imread("guppi-1.png", 0)
guppi2 = cv2.imread("guppi-2.png", 0)
guppi3 = cv2.imread("guppi-3.png", 0)
guppi4 = cv2.imread("guppi-4.png", 0)
guppi5 = cv2.imread("guppi-5.png", 0)
ikan1 = cv2.imread("ikan-1.png", 0)


# Peroleh kontur
jarakA = cv2.matchShapes(guppi2, guppi1, 
                         cv2.CONTOURS_MATCH_I1, 0)
jarakB = cv2.matchShapes(guppi3, guppi1, 
                         cv2.CONTOURS_MATCH_I1, 0)
jarakC = cv2.matchShapes(guppi4, guppi1, 
                         cv2.CONTOURS_MATCH_I1, 0)
jarakD = cv2.matchShapes(guppi5, guppi1, 
                         cv2.CONTOURS_MATCH_I1, 0)
jarakE = cv2.matchShapes(ikan1, guppi1, 
                         cv2.CONTOURS_MATCH_I1, 0)
                         
print("guppi-2 terhadap guppi-1 =", jarakA)
print("guppy-3 terhadap guppi-1 =", jarakB)
print("guppy-4 terhadap guppi-1 =", jarakC)
print("guppy-5 terhadap guppi-1 =", jarakD)
print("ikan-1 terhadap guppi-1  =", jarakE)

