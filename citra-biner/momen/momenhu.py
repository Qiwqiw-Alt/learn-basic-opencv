import cv2

citra = cv2.imread("citra-biner/img/ghost.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

mom = cv2.moments(kontur[0])
hu = cv2.HuMoments(mom)

for i in range(0, 7):
    print(f"hu[{i}]: {hu[i][0]}", end="\n")