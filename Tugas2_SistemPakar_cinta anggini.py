print("=== SISTEM PAKAR DIAGNOSA KESEHATAN ===")
print("Pilih gejala yang Anda rasakan (ketik angkanya saja, pisahkan dengan koma):")
print("1. Demam Ringan")
print("2. Demam Tinggi")
print("3. Pilek")
print("4. Batuk")
print("5. Sesak Napas")
print("6. Sakit Kepala")
print("7. Nyeri Otot")

pilihan = input("\nMasukkan pilihan angka gejala: ")
gejala = pilihan.split(",") 

print("\n--- HASIL DIAGNOSA ---")

if '1' in gejala and '3' in gejala and '4' in gejala:
    print("Hasil: Diagnosa FLU (Berdasarkan Rule 1)")

elif '2' in gejala and '4' in gejala and '5' in gejala:
    print("Hasil: Diagnosa COVID (Berdasarkan Rule 2)")

elif '2' in gejala and '6' in gejala and '7' in gejala:
    print("Hasil: Diagnosa COVID (Berdasarkan Rule 3)")

elif '2' in gejala and len(gejala) == 1:
    print("Hasil: Diagnosa DEMAM BIASA (Berdasarkan Rule 4)")

else:
    print("Hasil: PEMERIKSAAN LANJUT (Berdasarkan Rule 5)")

print("=======================================")