# Konversi ke citra biner

import cv2

citra = cv2.imread('airplane.png', cv2.IMREAD_GRAYSCALE)
ambang, binerA = cv2.threshold(citra, 128, 255, cv2.THRESH_BINARY)
ambang, binerB = cv2.threshold(citra, 128, 255, cv2.THRESH_BINARY_INV)

cv2.imshow('Asli', citra)
cv2.imshow('THRESH_BINARY', binerA)
cv2.imshow('THRESH_BINARY_INV', binerB)

cv2.waitKey(0)
