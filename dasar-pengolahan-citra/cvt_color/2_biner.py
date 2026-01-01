import cv2

citra = cv2.imread("img/goldhill.jpg", 0) #ubah ning abu abu sek
citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4)) 

ambang, binerA = cv2.threshold(citra_kecil, 128, 255, cv2.THRESH_BINARY)
ambang, binerB = cv2.threshold(citra_kecil, 128, 255, cv2.THRESH_BINARY_INV)

cv2.imshow("Aseli: ", citra_kecil)
cv2.imshow("THRESH_BINARY: ", binerA)
cv2.imshow("THRESH_BINARY_INV: ", binerB)
cv2.waitKey(0)
cv2.destroyAllWindows()        