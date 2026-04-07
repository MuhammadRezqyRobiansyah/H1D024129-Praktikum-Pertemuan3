import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga_per_item = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga_per_item')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')

stok_makanan = ctrl.Consequent(np.arange(0, 1001, 1), 'stok_makanan')

barang_terjual['Rendah'] = fuzz.trimf(barang_terjual.universe, [0, 0, 50])
barang_terjual['Sedang'] = fuzz.trimf(barang_terjual.universe, [0, 50, 100])
barang_terjual['Tinggi'] = fuzz.trimf(barang_terjual.universe, [50, 100, 100])

permintaan['Rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 150])
permintaan['Sedang'] = fuzz.trimf(permintaan.universe, [0, 150, 300])
permintaan['Tinggi'] = fuzz.trimf(permintaan.universe, [150, 300, 300])

harga_per_item['Murah'] = fuzz.trimf(harga_per_item.universe, [0, 0, 50000])
harga_per_item['Sedang'] = fuzz.trimf(harga_per_item.universe, [0, 50000, 100000])
harga_per_item['Mahal'] = fuzz.trimf(harga_per_item.universe, [50000, 100000, 100000])

profit['Rendah'] = fuzz.trimf(profit.universe, [0, 0, 2000000])
profit['Sedang'] = fuzz.trimf(profit.universe, [0, 2000000, 4000000])
profit['Banyak'] = fuzz.trimf(profit.universe, [2000000, 4000000, 4000000])

stok_makanan['Sedang'] = fuzz.trimf(stok_makanan.universe, [0, 0, 1000])
stok_makanan['Banyak'] = fuzz.trimf(stok_makanan.universe, [0, 1000, 1000])

aturan1 = ctrl.Rule(
    barang_terjual['Tinggi'] & permintaan['Tinggi'] &
    harga_per_item['Murah'] & profit['Banyak'],
    stok_makanan['Banyak']
)

aturan2 = ctrl.Rule(
    barang_terjual['Tinggi'] & permintaan['Tinggi'] &
    harga_per_item['Sedang'] & profit['Sedang'],
    stok_makanan['Sedang']
)

aturan3 = ctrl.Rule(
    barang_terjual['Tinggi'] & permintaan['Sedang'] &
    harga_per_item['Murah'] & profit['Sedang'],
    stok_makanan['Sedang']
)

aturan4 = ctrl.Rule(
    barang_terjual['Sedang'] & permintaan['Tinggi'] &
    harga_per_item['Murah'] & profit['Sedang'],
    stok_makanan['Sedang']
)

aturan5 = ctrl.Rule(
    barang_terjual['Sedang'] & permintaan['Tinggi'] &
    harga_per_item['Murah'] & profit['Banyak'],
    stok_makanan['Banyak']
)

aturan6 = ctrl.Rule(
    barang_terjual['Rendah'] & permintaan['Rendah'] &
    harga_per_item['Sedang'] & profit['Sedang'],
    stok_makanan['Sedang']
)

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6])
system = ctrl.ControlSystemSimulation(engine)

system.input['barang_terjual'] = 80
system.input['permintaan'] = 255
system.input['harga_per_item'] = 25000
system.input['profit'] = 3500000

system.compute()

print("=" * 55)
print("  STUDI KASUS 1 - TOKO HEWAN 'UDIN PET SHOP'")
print("  Logika Fuzzy Mamdani - Optimasi Stok Makanan Hewan")
print("=" * 55)
print(f"\n  Input:")
print(f"  - Barang Terjual  : 80 unit")
print(f"  - Permintaan      : 255 unit")
print(f"  - Harga per Item  : Rp 25.000")
print(f"  - Profit          : Rp 3.500.000")
print(f"\n  Output:")
print(f"  - Stok Makanan    : {system.output['stok_makanan']:.2f} unit")
print("=" * 55)

stok_makanan.view(sim=system)
input("\nTekan ENTER untuk menutup grafik hasil...")