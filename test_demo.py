#!/usr/bin/env python3
"""
Testing script untuk KTP Blockchain CLI
Demonstrasi semua fitur utama - Compatible dengan Windows/Linux/Mac
"""

import os
import sys
import time
import subprocess

def run_command(cmd):
    """Jalankan command dan tampilkan output"""
    try:
        result = subprocess.run(cmd, shell=True, check=True, 
                              capture_output=False, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        return False

def print_section(title):
    """Print section header"""
    print("\n" + "="*60)
    print(title)
    print("="*60 + "\n")

def main():
    print_section("KTP BLOCKCHAIN CLI - DEMO TEST")
    
    # Clean up previous data
    print("🧹 Cleaning up previous data...")
    files_to_remove = ['ktp_blockchain.json', 'ktp_data.enc', 'encryption.key']
    for file in files_to_remove:
        if os.path.exists(file):
            os.remove(file)
            print(f"   Removed: {file}")
    print()
    
    # Test 1: Tambah KTP pertama
    print("📝 Test 1: Menambah KTP #1 - Budi Santoso")
    run_command('python cli.py add --nik 3273010101990001 --nama "Budi Santoso" '
                '--alamat "Jl. Merdeka No. 123, Jakarta Pusat, DKI Jakarta 10110" '
                '--tanggal-lahir 1990-01-01')
    print()
    time.sleep(1)
    
    # Test 2: Tambah KTP kedua
    print("📝 Test 2: Menambah KTP #2 - Siti Aminah")
    run_command('python cli.py add --nik 3374020202920002 --nama "Siti Aminah" '
                '--alamat "Jl. Diponegoro No. 456, Semarang, Jawa Tengah 50241" '
                '--tanggal-lahir 1992-02-02')
    print()
    time.sleep(1)
    
    # Test 3: Tambah KTP ketiga
    print("📝 Test 3: Menambah KTP #3 - Ahmad Wijaya")
    run_command('python cli.py add --nik 3578030303880003 --nama "Ahmad Wijaya" '
                '--alamat "Jl. Basuki Rahmat No. 789, Surabaya, Jawa Timur 60271" '
                '--tanggal-lahir 1988-03-03')
    print()
    time.sleep(1)
    
    # Test 4: List semua KTP
    print("📋 Test 4: Menampilkan semua KTP")
    run_command('python cli.py list')
    print()
    time.sleep(2)
    
    # Test 5: Verifikasi KTP #1
    print("🔍 Test 5: Verifikasi KTP #1 - Budi Santoso")
    run_command('python cli.py verify --nik 3273010101990001')
    print()
    time.sleep(2)
    
    # Test 6: Show detail KTP
    print("👤 Test 6: Menampilkan detail KTP #2 - Siti Aminah")
    run_command('python cli.py show --nik 3374020202920002')
    print()
    time.sleep(2)
    
    # Test 7: Update KTP
    print("✏️  Test 7: Update alamat Budi Santoso")
    run_command('python cli.py update --nik 3273010101990001 '
                '--alamat "Jl. Sudirman No. 999, Jakarta Selatan, DKI Jakarta 12920"')
    print()
    time.sleep(1)
    
    # Test 8: Verifikasi setelah update
    print("🔍 Test 8: Verifikasi KTP setelah update")
    run_command('python cli.py verify --nik 3273010101990001')
    print()
    time.sleep(2)
    
    # Test 9: Update multiple fields
    print("✏️  Test 9: Update nama dan alamat Ahmad Wijaya")
    run_command('python cli.py update --nik 3578030303880003 '
                '--nama "Ahmad Wijaya Kusuma" '
                '--alamat "Jl. Pahlawan No. 111, Surabaya, Jawa Timur 60282"')
    print()
    time.sleep(1)
    
    # Test 10: History untuk NIK spesifik
    print("📜 Test 10: History blockchain untuk Budi Santoso")
    run_command('python cli.py history --nik 3273010101990001')
    print()
    time.sleep(2)
    
    # Test 11: Validate chain integrity
    print("✅ Test 11: Validasi integritas blockchain")
    run_command('python cli.py validate-chain')
    print()
    time.sleep(2)
    
    # Test 12: Full blockchain history
    print("📜 Test 12: Full blockchain history (semua blok)")
    run_command('python cli.py history')
    print()
    
    print_section("✅ DEMO TEST SELESAI")
    print("File yang dihasilkan:")
    print("- ktp_blockchain.json (Blockchain storage)")
    print("- ktp_data.enc (Encrypted KTP data)")
    print("- encryption.key (Encryption key)")
    print()
    print("Gunakan 'python cli.py --help' untuk melihat semua command")
    print()

if __name__ == "__main__":
    main()