import cv2

citra = cv2.imread("img/goldhill.jpg", -1)

bagian = citra[180:490, 170:425]
cv2.imshow("Irisan", bagian)
cv2.waitKey(0)
cv2.destroyAllWindows()