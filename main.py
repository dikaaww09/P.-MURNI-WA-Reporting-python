from services.erp_service import get_data_harian, get_data_bulanan
from services.whatsapp_service import send_wa
# Sekarang kita panggil dari dua file yang berbeda
from utils.harian_formatter import format_laporan_harian
from utils.bulanan_formatter import format_laporan_bulanan

def eksekusi_laporan_harian():
    print("--- Menjalankan Laporan Harian ---")
    data = get_data_harian()
    pesan = format_laporan_harian(data)
    hasil = send_wa(pesan)
    
    if hasil.get('status'):
        print("✅ Laporan Harian terkirim!")
    else:
        print(f"❌ Gagal: {hasil.get('reason')}")

def eksekusi_laporan_bulanan():
    print("--- Menjalankan Laporan Bulanan ---")
    data = get_data_bulanan()
    pesan = format_laporan_bulanan(data)
    hasil = send_wa(pesan)
    
    if hasil.get('status'):
        print("✅ Laporan Bulanan terkirim!")
    else:
        print(f"❌ Gagal: {hasil.get('reason')}")

if __name__ == "__main__":
    # Pilih mana yang mau kamu tes sekarang:
    # 1. Tes Harian
    eksekusi_laporan_bulanan()
    
    # 2. Tes Bulanan (Hapus tanda pagar di bawah kalau mau tes bulanan)
    # eksekusi_laporan_bulanan()m