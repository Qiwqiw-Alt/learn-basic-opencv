import cv2

citra = cv2.imread("citra-biner/img/ghost.png")

if not citra is None:
    cieluv = cv2.cvtColor(citra, cv2.COLOR_BGR2Luv)

    #informasi piksel pojok kiri atas
    print(f"L: {cieluv[0, 0, 0]}, u: {cieluv[0, 0, 1]}, v: {cieluv[0, 0, 2]}")

    cv2.imshow("Hasil cieluv", cieluv)
    cv2.waitKey(0)
    cv2.destroyAllWindows()