import cv2

citra = cv2.imread("img/goldhill.jpg", -1)

print(citra.shape)
print(citra.shape[0])
print(citra.shape[1])