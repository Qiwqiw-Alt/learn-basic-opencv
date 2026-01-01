import cv2

citra = cv2.imread("img/goldhill.jpg")
print(citra[0, 1])
print(citra[0, 1, 0])
print(citra[0, 1, 1])
print(citra[0, 1, 2])
