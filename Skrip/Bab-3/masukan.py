while True:
    try:
        masukan = input('Masukkan bilangan: ')
        bilangan = int(masukan)
        break
    except ValueError:
        print('Salah dalam memasukkan bilangan!')
        
print('Bilangan =', bilangan)
