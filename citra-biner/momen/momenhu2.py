import cv2
import math as m

citra = cv2.imread("citra-biner/img/ghost.png", 0)

kontur, hirearki = cv2.findContours(citra, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

mom = cv2.moments(kontur[0])
hu = cv2.HuMoments(mom)

for i in range(0, 7):
    val = float(hu[i])
    hu[i] = -1 * m.copysign(1.0, val) * m.log(abs(val))
    print(f"hu[{i}]: {hu[i][0]}")