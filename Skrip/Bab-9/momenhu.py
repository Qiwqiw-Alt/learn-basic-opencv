# Momen Hu

import cv2
   
# Baca citra biner 
citra = cv2.imread("guppi-5.png", 0)

# Peroleh kontur
citra2, kontur, hierarki = cv2.findContours(citra, 
   cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
   
mom = cv2.moments(kontur[0])
hu = cv2.HuMoments(mom)

print("hu[0] =", hu[0][0])
print("hu[1] =", hu[1][0])
print("hu[2] =", hu[2][0])
print("hu[3] =", hu[3][0])
print("hu[4] =", hu[4][0])
print("hu[5] =", hu[5][0])
print("hu[6] =", hu[6][0])

