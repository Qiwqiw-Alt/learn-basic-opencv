import cv2

citra = cv2.imread("citra-biner/img/ghost.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

keliling = cv2.arcLength(kontur[0], True)

print("Keliling =", keliling)