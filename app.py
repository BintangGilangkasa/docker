import pandas as pd
import os

nilai_str = os.getenv('DATA_NILAI', '85,90,78,92,88')
nilai = list(map(int, nilai_str.split(',')))

data = {'Nilai': nilai}
df = pd.DataFrame(data)

print('---Analisis Data Menjalankan---')
print(f'Rata-rata nilai: {df["Nilai"].mean()}')
print('---Selesai---')

#simpan CSV
df.to_csv('/app/output/hasil_analisis.csv', index=False)
print('Hasil disimpan')
print('selesai')