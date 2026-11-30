x = 9 
z = 19
total_sewa = 0
jumlah_transaksi = 0
persen_diskon = 5 + x
batas_diskon = 300000 + z * 1000

print("=== MINI SISTEM PENYEWAAN KENDARAAN ===")
print("x =", x, "z =", z)
print("Diskon:", persen_diskon, "persen")
print("Batas diskon: Rp", batas_diskon)
print("1. sepeda        - Rp 20.000/hari")
print("2. Motor matic   - Rp 75.000/hari")
print("3. Motor sport   - Rp 100.000/hari")
print("4. Mobil         - Rp 300.000/hari")
print("0. selesai")

while True :
    pilihan = int(input("pilih kendaraan (0-4): "))

    if pilihan == 0:
        break
    elif pilihan == 1:
        Harga = 20000
    elif pilihan == 2:
        Harga = 75000
    elif pilihan == 3:   
        Harga = 100000
    elif pilihan == 4:
        Harga = 300000
    else:
        print("Pilihan tidak valid!")
        continue

    lama_sewa = int(input("lama sewa (hari): "))    
    if lama_sewa < 1:
        print("lama sewa minimal 1 hari!")
        continue

    subtotal = Harga * lama_sewa
    total_sewa += subtotal
    jumlah_transaksi += 1
    print("subtotal: Rp", subtotal)

if total_sewa >= batas_diskon:
    diskon = total_sewa * persen_diskon // 100
else:
    diskon = 0
total_bayar = total_sewa - diskon

print("=== RINGKASAN ===")
print("Jumlah transaksi:", jumlah_transaksi)
print("Total sebelum diskon: Rp", total_sewa)
print("Diskon: Rp", diskon)
print("Total bayar: Rp", total_bayar)
print("Terima kasih, program selesai.")