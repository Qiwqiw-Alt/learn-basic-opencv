# Perwujudan fungsi dengan nilai balik

def ganjil(bilangan):
    hasil = bilangan % 2
    return(hasil == 1)


# Bagian pemanggilan fungsi
print("5 adalah ganjil?", ganjil(5))
print("6 adalah ganjil?", ganjil(6))
