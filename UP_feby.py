ulang = "y"
while ulang == "y":
    #judul
    print("parkir kendaraan")
    #input
    jenis=input("masukkan nama kendaraan (sepeda motor/mobil/bus) :")
    lama = int(input("masukkan lama parkir (jam) :"))
    #percabangan tarif
    if jenis.lower()=="sepeda motor" or jenis.lower()=="motor":
        tarif=2000
    elif jenis.lower() == "mobil":
        tarif=5000
    elif jenis.lower() == "bus":
        tarif=10000
    else:
        tarif = 0
    #tarif tambahan
    biaya = tarif * lama
    if lama > 5:
        tambah = 5000
    else:
        tambah = 0
    #setelah adanya biaya tambahan
    totalakhir = biaya + tambah
    #output
    print("\njenis kendaraan :", jenis)
    print("lama parkir:", lama,"jam")
    print("tarif per jam:", tarif)
    print("biaya parkir:", biaya)
    print("biaya tambahan:", tambah)
    print("total pembayaran:", totalakhir)
    #while 
    ulang = input("apakah anda ingin parkir lagi? (y/t) :").lower()
#tanpa while
print("kalian keluar dari parkiran")