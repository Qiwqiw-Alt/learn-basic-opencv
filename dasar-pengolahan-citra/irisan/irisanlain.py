import cv2
citra = cv2.imread("img/goldhill.jpg", -1)

citra_kecil = cv2.resize(citra, (citra.shape[1] // 4, citra.shape[0] // 4))

bagianA = citra_kecil[0:25, ..., :]
bagianB = citra_kecil[..., 250:, :]

cv2.imshow('Bagian A: ', bagianA)
cv2.imshow('Bagian B: ', bagianB)

cv2.waitKey(0)