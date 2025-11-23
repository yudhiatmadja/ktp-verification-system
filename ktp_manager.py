import hashlib
import json
import os
from typing import Dict, Optional
from cryptography.fernet import Fernet
from datetime import datetime

class KTPManager:
    """Manager untuk menyimpan dan mengelola data KTP terenkripsi"""
    
    def __init__(self, storage_file: str = "ktp_data.enc", key_file: str = "encryption.key"):
        self.storage_file = storage_file
        self.key_file = key_file
        self.cipher = self._load_or_create_cipher()
        self.data: Dict[str, Dict] = self._load_data()
    
    def _load_or_create_cipher(self) -> Fernet:
        """Load atau buat encryption key"""
        if os.path.exists(self.key_file):
            with open(self.key_file, 'rb') as f:
                key = f.read()
        else:
            key = Fernet.generate_key()
            with open(self.key_file, 'wb') as f:
                f.write(key)
        return Fernet(key)
    
    def _load_data(self) -> Dict:
        """Load data terenkripsi dari file"""
        if not os.path.exists(self.storage_file):
            return {}
        
        try:
            with open(self.storage_file, 'rb') as f:
                encrypted_data = f.read()
            decrypted_data = self.cipher.decrypt(encrypted_data)
            return json.loads(decrypted_data.decode())
        except Exception as e:
            print(f"Warning: Tidak bisa load data: {e}")
            return {}
    
    def _save_data(self):
        """Simpan data terenkripsi ke file"""
        json_data = json.dumps(self.data, indent=2)
        encrypted_data = self.cipher.encrypt(json_data.encode())
        with open(self.storage_file, 'wb') as f:
            f.write(encrypted_data)
    
    def calculate_ktp_hash(self, ktp_data: Dict) -> str:
        """Hitung hash dari data KTP untuk disimpan di blockchain"""
        # Buat string deterministic dari data KTP
        hash_input = f"{ktp_data['nik']}|{ktp_data['nama']}|{ktp_data['alamat']}|{ktp_data['tanggal_lahir']}"
        return hashlib.sha256(hash_input.encode()).hexdigest()
    
    def add_ktp(self, nik: str, nama: str, alamat: str, tanggal_lahir: str) -> Dict:
        """Tambah data KTP baru"""
        if nik in self.data:
            raise ValueError(f"NIK {nik} sudah terdaftar. Gunakan update untuk mengubah data.")
        
        ktp_data = {
            "nik": nik,
            "nama": nama,
            "alamat": alamat,
            "tanggal_lahir": tanggal_lahir,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
        
        # Hitung hash
        data_hash = self.calculate_ktp_hash(ktp_data)
        ktp_data["hash"] = data_hash
        
        # Simpan
        self.data[nik] = ktp_data
        self._save_data()
        
        return ktp_data
    
    def get_ktp(self, nik: str) -> Optional[Dict]:
        """Ambil data KTP berdasarkan NIK"""
        return self.data.get(nik)
    
    def update_ktp(self, nik: str, **updates) -> Dict:
        """Update data KTP"""
        if nik not in self.data:
            raise ValueError(f"NIK {nik} tidak ditemukan")
        
        ktp_data = self.data[nik].copy()
        
        # Update fields yang diberikan
        allowed_updates = ['nama', 'alamat', 'tanggal_lahir']
        for key, value in updates.items():
            if key in allowed_updates:
                ktp_data[key] = value
        
        ktp_data["updated_at"] = datetime.now().isoformat()
        
        # Hitung hash baru
        data_hash = self.calculate_ktp_hash(ktp_data)
        ktp_data["hash"] = data_hash
        
        # Simpan
        self.data[nik] = ktp_data
        self._save_data()
        
        return ktp_data
    
    def verify_ktp(self, nik: str, blockchain_hash: str) -> bool:
        """Verifikasi data KTP dengan hash di blockchain"""
        ktp_data = self.get_ktp(nik)
        if not ktp_data:
            return False
        
        current_hash = self.calculate_ktp_hash(ktp_data)
        return current_hash == blockchain_hash
    
    def list_all_ktp(self) -> Dict:
        """List semua KTP yang tersimpan"""
        return self.data
    
    def delete_ktp(self, nik: str):
        """Hapus data KTP (untuk testing)"""
        if nik in self.data:
            del self.data[nik]
            self._save_data()
    
    def display_ktp(self, nik: str):
        """Tampilkan data KTP"""
        ktp = self.get_ktp(nik)
        if not ktp:
            print(f"\n❌ KTP dengan NIK {nik} tidak ditemukan")
            return
        
        print("\n" + "="*60)
        print("DATA KTP")
        print("="*60)
        print(f"NIK           : {ktp['nik']}")
        print(f"Nama          : {ktp['nama']}")
        print(f"Alamat        : {ktp['alamat']}")
        print(f"Tanggal Lahir : {ktp['tanggal_lahir']}")
        print(f"Hash          : {ktp['hash']}")
        print(f"Dibuat        : {ktp['created_at']}")
        print(f"Diupdate      : {ktp['updated_at']}")
        print("="*60)