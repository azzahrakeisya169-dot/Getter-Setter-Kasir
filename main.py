from kasir import Produk, Keranjang

p1 = Produk("Kopi Kenangan", 25000, 40)
p2 = Produk("Susu UHT", 18000, 20)
p3 = Produk("Keyboard Gaming", 250000, 80)

keranjang_saya = Keranjang()

#member true
keranjang_saya.member = True
print("Set member:", keranjang_saya.member)

keranjang_saya.tambah_produk(p1, 7)
keranjang_saya.tambah_produk(p2, 6)
keranjang_saya.hapus_produk("Susu UHT")
keranjang_saya.bayar(500000)

#cek sisa stock setelah pembelian
print("========== Cek stock ============")
keranjang_saya.cek_stock()