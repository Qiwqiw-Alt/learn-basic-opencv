import cv2

citra = cv2.imread("img/goldhill.jpg", 0) #ubah ning abu abu sek
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4)) 

ambang1, binerA = cv2.threshold(citra_kecil, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU) #pake otsu
ambang2, binerB = cv2.threshold(citra_kecil, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU) # ini juga

cv2.imshow("Aseli: ", citra_kecil)
cv2.imshow("THRESH_BINARY-nilai ambang: " + str(int(ambang1)) , binerA)
cv2.imshow("THRESH_BINARY_INV-nilai ambang: " + str(int(ambang2)), binerB)
cv2.waitKey(0)
cv2.destroyAllWindows()        