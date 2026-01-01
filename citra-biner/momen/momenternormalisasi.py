import cv2

citra = cv2.imread("citra-biner/img/ghost.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

mom = cv2.moments(kontur[0])

print("nu20: ", mom["nu20"])
print("nu11: ", mom["nu11"])
print("nu02: ", mom["nu02"])
print("nu30: ", mom["nu30"])
print("nu21: ", mom["nu21"])
print("nu12: ", mom["nu12"])
print("nu03: ", mom["nu03"])