import cv2
import numpy as np
import os

pengenalanWajah = cv2.LBPHFaceRecognizer_create()
detektor = cv2.CascadeClassifier("pengenalan-wajah/model/haarcascade_frontalface_default.xml")

def perolehCitraDanLabel(lintasan):
    #peroleh semua subfolder di lintasan
    daftarFolderCitra = [os.path.join(lintasan, f) for f in os.listdir(lintasan)]

    #mula - mmula, daftarSampelWajah dan daftaraIdWajah berupa senarai kosong
    daftarSampelWajah = []
    daftarIdWajah = []

    for folderCitra in daftarFolderCitra:
        daftarBerkas = os.listdir(folderCitra)
        for berkas in daftarBerkas:
            berkasCitra = folderCitra + "\\" + berkas
            print(f"Pemrosesan berkas citra {berkasCitra}")

            #baca berkas citra
            citra = cv2.imread(berkasCitra, 0)

            #ambil angka, buang s
            idWajah = os.path.basename(folderCitra)[1: ]
            idWajah = int(idWajah)

            #ambil Wajah
            daftarWajah = detektor.detectMultiScale(citra)

            #simpan wajah dan ID ke senarai
            for (x, y, w, h) in daftarWajah:
                daftarSampelWajah.append(citra[y : y + h, x : x + w])
                daftarIdWajah.append(idWajah)

    return daftarSampelWajah, daftarIdWajah

#proses pelatihan
daftarWajah, daftarIdWajah = perolehCitraDanLabel("pengenalan-wajah/att_faces")
pengenalanWajah.train(daftarWajah, np.array(daftarIdWajah))
pengenalanWajah.save("pengenalan-wajah\model\pelatihan.yml")