#!/usr/bin/env python3
"""
KTP Blockchain CLI
Sistem verifikasi dan audit KTP menggunakan mini blockchain
"""

import argparse
import sys
from datetime import datetime
from blockchain import Blockchain
from ktp_manager import KTPManager

BLOCKCHAIN_FILE = "ktp_blockchain.json"
KTP_DATA_FILE = "ktp_data.enc"
KEY_FILE = "encryption.key"

def init_system():
    """Inisialisasi blockchain dan KTP manager"""
    blockchain = Blockchain.load_from_file(BLOCKCHAIN_FILE)
    ktp_manager = KTPManager(KTP_DATA_FILE, KEY_FILE)
    return blockchain, ktp_manager

def save_blockchain(blockchain):
    """Simpan blockchain ke file"""
    blockchain.save_to_file(BLOCKCHAIN_FILE)

def cmd_add(args):
    """Tambah data KTP baru"""
    blockchain, ktp_manager = init_system()
    
    try:
        # Tambah ke KTP manager
        ktp_data = ktp_manager.add_ktp(
            nik=args.nik,
            nama=args.nama,
            alamat=args.alamat,
            tanggal_lahir=args.tanggal_lahir
        )
        
        # Tambah hash ke blockchain
        blockchain_data = {
            "type": "ADD_KTP",
            "nik": args.nik,
            "hash": ktp_data["hash"],
            "timestamp": datetime.now().isoformat()
        }
        block = blockchain.add_block(blockchain_data)
        save_blockchain(blockchain)
        
        print("\n✅ KTP berhasil ditambahkan!")
        print(f"NIK: {args.nik}")
        print(f"Hash: {ktp_data['hash']}")
        print(f"Block #{block.index} - Hash: {block.hash[:16]}...")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

def cmd_verify(args):
    """Verifikasi data KTP"""
    blockchain, ktp_manager = init_system()
    
    # Ambil data KTP
    ktp_data = ktp_manager.get_ktp(args.nik)
    if not ktp_data:
        print(f"\n❌ NIK {args.nik} tidak ditemukan dalam database")
        sys.exit(1)
    
    # Ambil hash dari blockchain
    latest_block = blockchain.get_latest_block_by_nik(args.nik)
    if not latest_block:
        print(f"\n❌ NIK {args.nik} tidak ditemukan dalam blockchain")
        sys.exit(1)
    
    blockchain_hash = latest_block.data.get("hash")
    current_hash = ktp_manager.calculate_ktp_hash(ktp_data)
    
    # Verifikasi
    is_valid = (current_hash == blockchain_hash)
    
    print("\n" + "="*60)
    print("VERIFIKASI KTP")
    print("="*60)
    print(f"NIK              : {args.nik}")
    print(f"Nama             : {ktp_data['nama']}")
    print(f"Hash Saat Ini    : {current_hash}")
    print(f"Hash Blockchain  : {blockchain_hash}")
    print(f"Block Index      : #{latest_block.index}")
    print(f"Block Hash       : {latest_block.hash[:16]}...")
    print("-"*60)
    
    if is_valid:
        print("Status           : ✅ VALID")
        print("Data KTP sesuai dengan record di blockchain")
    else:
        print("Status           : ❌ TIDAK VALID")
        print("Data KTP telah dimodifikasi atau tidak konsisten!")
    
    print("="*60)

def cmd_update(args):
    """Update data KTP"""
    blockchain, ktp_manager = init_system()
    
    try:
        # Buat dictionary update
        updates = {}
        if args.nama:
            updates['nama'] = args.nama
        if args.alamat:
            updates['alamat'] = args.alamat
        if args.tanggal_lahir:
            updates['tanggal_lahir'] = args.tanggal_lahir
        
        if not updates:
            print("\n❌ Tidak ada data yang diupdate")
            sys.exit(1)
        
        # Update KTP
        ktp_data = ktp_manager.update_ktp(args.nik, **updates)
        
        # Tambah blok baru untuk audit trail
        blockchain_data = {
            "type": "UPDATE_KTP",
            "nik": args.nik,
            "hash": ktp_data["hash"],
            "updates": list(updates.keys()),
            "timestamp": datetime.now().isoformat()
        }
        block = blockchain.add_block(blockchain_data)
        save_blockchain(blockchain)
        
        print("\n✅ KTP berhasil diupdate!")
        print(f"NIK: {args.nik}")
        print(f"Fields diupdate: {', '.join(updates.keys())}")
        print(f"Hash baru: {ktp_data['hash']}")
        print(f"Block #{block.index} - Hash: {block.hash[:16]}...")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)

def cmd_history(args):
    """Tampilkan history blockchain untuk NIK tertentu atau semua"""
    blockchain, ktp_manager = init_system()
    
    if args.nik:
        blocks = blockchain.get_blocks_by_nik(args.nik)
        if not blocks:
            print(f"\n❌ Tidak ada history untuk NIK {args.nik}")
            sys.exit(1)
        
        print("\n" + "="*80)
        print(f"HISTORY BLOCKCHAIN - NIK: {args.nik}")
        print("="*80)
        
        for block in blocks:
            print(f"\nBlock #{block.index}")
            print(f"Timestamp: {datetime.fromtimestamp(block.timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Type: {block.data.get('type')}")
            print(f"Hash: {block.data.get('hash')}")
            if 'updates' in block.data:
                print(f"Updated Fields: {', '.join(block.data['updates'])}")
            print(f"Block Hash: {block.hash}")
            print("-"*80)
    else:
        blockchain.display_chain()

def cmd_show(args):
    """Tampilkan data KTP"""
    blockchain, ktp_manager = init_system()
    ktp_manager.display_ktp(args.nik)

def cmd_list(args):
    """List semua KTP"""
    blockchain, ktp_manager = init_system()
    all_ktp = ktp_manager.list_all_ktp()
    
    if not all_ktp:
        print("\n❌ Tidak ada data KTP")
        return
    
    print("\n" + "="*80)
    print("DAFTAR KTP")
    print("="*80)
    print(f"{'NIK':<20} {'Nama':<30} {'Tanggal Lahir':<15}")
    print("-"*80)
    
    for nik, data in all_ktp.items():
        print(f"{nik:<20} {data['nama']:<30} {data['tanggal_lahir']:<15}")
    
    print("="*80)
    print(f"Total: {len(all_ktp)} KTP")

def cmd_validate_chain(args):
    """Validasi integritas blockchain"""
    blockchain, _ = init_system()
    
    is_valid = blockchain.is_chain_valid()
    
    print("\n" + "="*60)
    print("VALIDASI BLOCKCHAIN")
    print("="*60)
    print(f"Total Blocks: {len(blockchain.chain)}")
    print(f"Status: {'✅ VALID' if is_valid else '❌ TIDAK VALID'}")
    
    if is_valid:
        print("Blockchain integrity: OK")
    else:
        print("Blockchain telah dimodifikasi atau corrupted!")
    
    print("="*60)

def main():
    parser = argparse.ArgumentParser(
        description="KTP Blockchain CLI - Sistem Verifikasi KTP",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Command: add
    parser_add = subparsers.add_parser('add', help='Tambah KTP baru')
    parser_add.add_argument('--nik', required=True, help='Nomor Induk Kependudukan')
    parser_add.add_argument('--nama', required=True, help='Nama lengkap')
    parser_add.add_argument('--alamat', required=True, help='Alamat lengkap')
    parser_add.add_argument('--tanggal-lahir', required=True, help='Tanggal lahir (YYYY-MM-DD)')
    parser_add.set_defaults(func=cmd_add)
    
    # Command: verify
    parser_verify = subparsers.add_parser('verify', help='Verifikasi data KTP')
    parser_verify.add_argument('--nik', required=True, help='NIK yang akan diverifikasi')
    parser_verify.set_defaults(func=cmd_verify)
    
    # Command: update
    parser_update = subparsers.add_parser('update', help='Update data KTP')
    parser_update.add_argument('--nik', required=True, help='NIK yang akan diupdate')
    parser_update.add_argument('--nama', help='Nama baru')
    parser_update.add_argument('--alamat', help='Alamat baru')
    parser_update.add_argument('--tanggal-lahir', help='Tanggal lahir baru')
    parser_update.set_defaults(func=cmd_update)
    
    # Command: history
    parser_history = subparsers.add_parser('history', help='Tampilkan history blockchain')
    parser_history.add_argument('--nik', help='NIK spesifik (optional)')
    parser_history.set_defaults(func=cmd_history)
    
    # Command: show
    parser_show = subparsers.add_parser('show', help='Tampilkan data KTP')
    parser_show.add_argument('--nik', required=True, help='NIK yang akan ditampilkan')
    parser_show.set_defaults(func=cmd_show)
    
    # Command: list
    parser_list = subparsers.add_parser('list', help='List semua KTP')
    parser_list.set_defaults(func=cmd_list)
    
    # Command: validate
    parser_validate = subparsers.add_parser('validate-chain', help='Validasi integritas blockchain')
    parser_validate.set_defaults(func=cmd_validate_chain)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)

if __name__ == "__main__":
    main()