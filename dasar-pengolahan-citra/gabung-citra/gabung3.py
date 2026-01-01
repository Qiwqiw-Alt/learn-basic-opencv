import cv2

bGirl = cv2.imread("img/bGirl.jpg")
crop1 = bGirl[0:512, 0:512]

goldhill = cv2.imread("img/goldhill.jpg")
crop2 = goldhill[0:512, 0:512]

hasilA = cv2.addWeighted(crop1, 0.5, crop2, 0.5, 0)
cv2.imshow("Alfa: 0.5, beta: 0.5, gama: 0", hasilA)

hasilB = cv2.addWeighted(crop1, 0.7, crop2, 0.3, 0)
cv2.imshow("Alfa: 0.7, beta: 0.3, gama: 0", hasilB)

hasilC = cv2.addWeighted(crop1, 0.3, crop2, 0.7, 0)
cv2.imshow("Alfa: 0.3, beta: 0.7, gama: 0", hasilC)

cv2.waitKey(0)
cv2.destroyAllWindows()