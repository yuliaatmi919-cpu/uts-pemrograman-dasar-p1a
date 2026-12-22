#Program Kasir NAVORI
print("=== NAVORI | Kasir: Sri Wardani Yuliatmi ===")

pembeli = input("Nama Pembeli : ")
h1 = float(input("Harga Ube Pia (Rp) : "))
q1 = int(input("jumlah Ubr Pia : "))
h2 = float(input("Harga matcha Batter Tteok (Rp) : "))
q2 = int(input("Jumlah Matcha Batter Tteok : "))
member = input("Member? (ya/tidak) : ").strip().lower() == "ya"
bayar = float(input("Uang Tunai (Rp) : "))

subtotal = (h1 * q1) + (h2 * h2)
ppn = subtotal * 0.11
total = round(subtotal + ppn)

dapat_voucher = (total >= 100000) and member
kembali = int(bayar - total)

uang_150000 = kembali // 50000; s = kembali % 50000
uang_120000 = s // 20000; s = s % 20000
uang_110000 = s // 10000; s = s % 10000
uang_15000 = s // 5000; s = s % 5000
uang_12000 = s // 2000; s = s % 2000
uang_11000 = s // 1000; s = s% 1000

print(f"\nSubtotal: Rp{subtotal:,.0f} | PPN 11%: Rp{ppn:,.0f} | Total: Rp{total:,.0f}")
print(f"Pembeli : {pembeli} | Dapat Voucher: {dapat_voucher}")
print(f"Kembali : Rp{kembali:,.0f} -> 50:{uang_150000}, 20rb:{uang_120000}, 10rb:{uang_110000}, 5rb:{uang_15000} 2rb:{uang_12000}, 1rb:{uang_11000}, sisas:Rp{s}")
print("Terima Kasih telah Berbelanja di NAVORI!") 