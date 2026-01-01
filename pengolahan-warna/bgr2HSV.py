import cv2

citra = cv2.imread("citra-biner/img/ghost.png")
if not citra is None:
    hsv = cv2.cvtColor(citra, cv2.COLOR_BGR2HSV)

    #informasi piksel pojok kiri atas
    print(f"H: {hsv[0, 0, 0]}, S: {hsv[0, 0, 1]}, V: {hsv[0, 0, 2]}")
    
    cv2.imshow("Hasil hsv", hsv)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
