import cv2

citra = cv2.imread("img/goldhill.jpg", 0)

print(citra[0:2, 0:4])