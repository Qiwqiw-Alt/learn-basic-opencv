import cv2

citra = cv2.imread("transform-morfologis/img/hello.png")
print(citra.shape)
cv2.imshow("Before", citra)

citra = cv2.resize(citra, (citra.shape[1] // 2, citra.shape[0] // 2))
cv2.imwrite("transform-morfologis/img/hello-resize-2x.png", citra)
cv2.imshow("Setelah before", citra)
print(citra.shape)
cv2.waitKey(0)
cv2.destroyAllWindows()