# lat diskon ujian (y/n)

duit = int(input("masukkan duit: Rp "))
mahasiswa = input("anda mengikuti asesmen CLO (Y/N): ")
hasil = 0
if mahasiswa.upper() == 'Y': 
    diskon = int(duit * 0.35)
    hasil = duit - diskon
    print(f"Memperoleh potongan 35% dari: {duit} =  {duit} -  {diskon} =  Rp {hasil}")
else:
    print(f"duit yang harus di bayar: {duit}")  