def format_laporan_bulanan(data):
    return f"""📊 📱 LAPORAN PENJUALAN BULANAN

🏪 {data['nama_toko']}
📅 Periode: {data['periode']}

💰 RINGKASAN PENJUALAN
💰 Omzet Bulan Ini: Rp {data['omzet']:,}
🎯 Target Omzet Bulan Ini: Rp {data['target_omzet']:,}

📊 Pencapaian Target:
➡️ {data['pencapaian_persen']}% dari target
📈 Status: {data['status_target']}

🧾 Total transaksi: {data['total_transaksi']} order

📊 PERBANDINGAN KINERJA
Target: Rp {data['target_omzet']:,}
Realisasi: Rp {data['omzet']:,}
Selisih: Rp {data['selisih']:,}

📈 Growth vs Bulan Lalu:
➡️ {data['growth_icon']} {data['growth_percent']}%

👉 Insight:
{data['insight']}

🔥 PRODUK TERLARIS
{data['top_products']}

⚠️ PRODUK KURANG LAKU
{data['low_products']}

👤 DATA PELANGGAN
👤 Pelanggan baru: {data['pelanggan_baru']}
🔁 Repeat order: {data['repeat_order_percent']}%

📦 STOK PENTING
🔥 Fast moving: {data['stok']['fast']}
⚠️ Hampir habis: {data['stok']['alert']}
🧊 Slow moving: {data['stok']['slow']}

📣 EVALUASI PROMO
Promo berjalan: {data['promo_aktif']}
Hasil: {data['promo_hasil']}

📊 TARGET BULAN DEPAN
💰 Target Omzet: Rp {data['target_depan']:,}
🎯 Fokus: {data['fokus_depan']}"""