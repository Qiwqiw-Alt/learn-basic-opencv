import cv2
import numpy as np


image_path = "citra-biner/img/daun2.jpg"
image = cv2.imread(image_path)

gray_object = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
_, mask_object = cv2.threshold(gray_object, 250, 255, cv2.THRESH_BINARY_INV)


black_bg_object = np.zeros_like(image)

# Ambil hanya bagian objek (daun)
result_object = cv2.bitwise_and(image, image, mask=mask_object)
result_object = cv2.add(result_object, black_bg_object)


output_path = "citra-biner/img/daun2_bg_hitam.jpg"
cv2.imwrite(output_path, result_object)

output_path