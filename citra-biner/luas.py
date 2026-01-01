import cv2

citra = cv2.imread("citra-biner/img/hello2.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

luas = cv2.contourArea(kontur[0], False)
print("Luas: ", luas)