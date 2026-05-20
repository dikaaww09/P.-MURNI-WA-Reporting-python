def format_laporan_harian(data):
    return f"""LAPORAN HARIAN CABANG
🏪 Cabang : {data['cabang']}
📅 {data['tanggal']}
━━━━━━━━━━━
💰 HASIL PENJUALAN
• Omzet Hari Ini : Rp {data['omzet']:,}
• Naik/Turun dari Kemarin : {data['growth']}
• Total Transaksi : {data['total_transaksi']}
• Target Omzet : Rp {data['target']:,}
• Capaian : {data['capaian']}
• Gap : {data['gap']}
━━━━━━━━━━━
💳 METODE PEMBAYARAN
• Cash : {data['pembayaran']['cash']}%
• QRIS / E-wallet : {data['pembayaran']['qris']}%
• Transfer : {data['pembayaran']['transfer']}%
━━━━━━━━━━━
⚠️ OPERASIONAL
• Kendala : {data['kendala']}
"""