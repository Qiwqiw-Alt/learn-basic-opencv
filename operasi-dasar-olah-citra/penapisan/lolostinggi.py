import cv2
import numpy as np

citra = cv2.imread("histogram/img/jalan_redup-resize-4x.jpg")

kernelA = np.float32([[0, -1, 0], [-1, 4, -1], [0, -1, 0]])
kernelB = np.float32([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]])
kernelC = np.float32([[1, -2, 1], [-2, 4, -2], [1, -2, 1]])

terfilterA = cv2.filter2D(citra, -1, kernelA)
terfilterB = cv2.filter2D(citra, -1, kernelB)
terfilterC = cv2.filter2D(citra, -1, kernelC)
                                                              
hasil1 = np.hstack((citra, terfilterA))
hasil2 = np.hstack((terfilterB, terfilterC))
hasil = np.vstack((hasil1, hasil2))

cv2.imshow("Hasil", hasil)
cv2.waitKey(0)
cv2.destroyAllWindows()