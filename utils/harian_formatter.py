def format_laporan_harian(data):
    """
    Mengubah dictionary data harian menjadi teks laporan WhatsApp.
    """
    return f"""LAPORAN HARIAN CABANG
🏪 Cabang : {data.get('cabang', '-')}
📅 {data.get('tanggal', '-')}
━━━━━━━━━━━
💰 HASIL PENJUALAN
• Omzet Hari Ini : Rp {data.get('omzet', 0):,}
• Naik/Turun dari Kemarin : {data.get('growth', '-')}
• Total Transaksi : {data.get('total_transaksi', 0)}
• Target Omzet : Rp {data.get('target', 0):,}
• Capaian : {data.get('capaian', '-')}
• Gap : {data.get('gap', '-')}
━━━━━━━━━━━
💳 METODE PEMBAYARAN
• Cash : {data.get('pembayaran', {}).get('cash', 0)}%
• QRIS / E-wallet : {data.get('pembayaran', {}).get('qris', 0)}%
• Transfer : {data.get('pembayaran', {}).get('transfer', 0)}%
━━━━━━━━━━━
🔥 PERFORMA PRODUK
• Produk Paling Laku : {data.get('performa', {}).get('paling_laku', '-')}
• Produk Kurang Laku : {data.get('performa', {}).get('kurang_laku', '-')}
• Stok Menipis : {data.get('performa', {}).get('stok_menipis', '-')}
• Produk Banyak Ditanyakan : {data.get('performa', {}).get('banyak_tanya', '-')}
━━━━━━━━━━━
👥 KONDISI TOKO & CUSTOMER
• Jam Paling Ramai : {data.get('kondisi', {}).get('jam_ramai', '-')}
• Kondisi Customer : {data.get('kondisi', {}).get('status', '-')}
• Promo Paling Efektif : {data.get('kondisi', {}).get('promo', '-')}
━━━━━━━━━━━
⚠️ OPERASIONAL & EVALUASI
• Kendala Hari Ini : {data.get('evaluasi', {}).get('kendala', '-')}
• Catatan Penting : {data.get('evaluasi', {}).get('catatan', '-')}"""