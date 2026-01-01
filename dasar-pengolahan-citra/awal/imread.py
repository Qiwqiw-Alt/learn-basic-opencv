import cv2

citra = cv2.imread("img/goldhill.jpg", cv2.IMREAD_GRAYSCALE)

if not citra is None:
    tinggi, lebar = citra.shape

    citra_kecil = cv2.resize(citra, (lebar // 4, tinggi // 4))
    cv2.imshow("Gambar: ", citra_kecil)
    cv2.waitKey(0)
    cv2.destroyAllWindows()                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   