import cv2

citra = cv2.imread("citra-biner/img/ghost.png")

if citra is not None:
    CIELAB = cv2.cvtColor(citra, cv2.COLOR_BGR2Lab)

    #informasi piksel pojok kiri atas
    print(f"L: {CIELAB[0, 0, 0]}, a: {CIELAB[0, 0, 1]}, b: {CIELAB[0, 0, 2]}")

    cv2.imshow("Hasil CIELAB", CIELAB)
    cv2.waitKey(0)
    cv2.destroyAllWindows()