from datetime import datetime

def get_data_harian():
    # Simulasi data harian dari ERP
    return {
        "cabang": "P. MURNI Ponorogo",
        "tanggal": datetime.now().strftime("%d %B %Y"),
        "omzet": 5000000,
        "growth": "+5%",
        "total_transaksi": 45,
        "target": 7000000,
        "capaian": "71%",
        "gap": "-2.000.000",
        "pembayaran": {"cash": 60, "qris": 30, "transfer": 10},
        "performa": {
            "paling_laku": "Lip Cream Matte",
            "kurang_laku": "Eyeliner Pen",
            "stok_menipis": "Sunscreen Facetology",
            "banyak_tanya": "Shade Natural Powder"
        },
        "kondisi": {"jam_ramai": "16:00 - 18:00", "status": "Ramai", "promo": "Diskon Member"},
        "evaluasi": {"kendala": "Tidak ada", "catatan": "Customer cari shade natural"}
    }

def get_data_bulanan():
    # Simulasi data bulanan dari ERP
    return {
        "nama_toko": "P. MURNI Ponorogo",
        "periode": datetime.now().strftime("%B %Y"),
        "omzet": 150000000,
        "target_omzet": 140000000,
        "pencapaian_persen": 107,
        "status_target": "Melebihi Target",
        "total_transaksi": 1350,
        "selisih": 10000000,
        "growth_icon": "↑",
        "growth_percent": 12,
        "insight": "Penjualan naik karena peningkatan repeat order pelanggan lama.",
        "top_products": "1. Lip Cream\n2. Sunscreen\n3. Facial Wash",
        "low_products": "1. Eye Shadow Pallete",
        "pelanggan_baru": 85,
        "repeat_order_percent": 65,
        "stok": {"fast": "Lip Cream", "alert": "Sunscreen", "slow": "Eyeliner"},
        "promo_aktif": "Bundling Cantik Mei",
        "promo_hasil": "Sangat Efektif",
        "target_depan": 160000000,
        "fokus_depan": "Boost produk best seller & perbanyak bundling."
    }