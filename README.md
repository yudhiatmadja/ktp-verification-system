# KTP Blockchain CLI

Sistem verifikasi dan audit data KTP menggunakan mini blockchain lokal. Project ini dibuat sebagai portfolio untuk posisi Blockchain Engineer.

## 🎯 Fitur Utama

- ✅ **Tambah KTP**: Input dan enkripsi data KTP, simpan hash di blockchain
- ✅ **Verifikasi KTP**: Validasi integritas data dengan membandingkan hash
- ✅ **Update KTP**: Update data dengan audit trail di blockchain
- ✅ **History Blockchain**: Lihat semua perubahan data KTP
- ✅ **Enkripsi**: Data KTP terenkripsi dengan AES-256
- ✅ **Hashing**: SHA-256 untuk integrity verification
- ✅ **Proof of Work**: Mining sederhana untuk setiap blok

## 🏗️ Struktur Project

```
ktp-blockchain/
├── blockchain.py          # Core blockchain implementation
├── ktp_manager.py         # KTP data management & encryption
├── cli.py                 # CLI application
├── requirements.txt       # Python dependencies
├── README.md             # Documentation
├── test_demo.sh          # Testing script
│
# Generated files (gitignore)
├── ktp_blockchain.json   # Blockchain storage
├── ktp_data.enc          # Encrypted KTP data
└── encryption.key        # Encryption key
```

## 🚀 Installation

1. **Clone atau download project**

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Buat file CLI executable** (optional)
```bash
chmod +x cli.py
```

## 📖 Cara Penggunaan

### 1. Tambah KTP Baru

```bash
python cli.py add \
  --nik 3273010101990001 \
  --nama "Budi Santoso" \
  --alamat "Jl. Merdeka No. 123, Jakarta" \
  --tanggal-lahir 1990-01-01
```

### 2. Verifikasi KTP

```bash
python cli.py verify --nik 3273010101990001
```

Output:
```
============================================================
VERIFIKASI KTP
============================================================
NIK              : 3273010101990001
Nama             : Budi Santoso
Hash Saat Ini    : a5f2d8...
Hash Blockchain  : a5f2d8...
Block Index      : #1
Block Hash       : 00a7f3...
------------------------------------------------------------
Status           : ✅ VALID
Data KTP sesuai dengan record di blockchain
============================================================
```

### 3. Update Data KTP

```bash
python cli.py update \
  --nik 3273010101990001 \
  --alamat "Jl. Sudirman No. 456, Jakarta"
```

### 4. Lihat Data KTP

```bash
python cli.py show --nik 3273010101990001
```

### 5. List Semua KTP

```bash
python cli.py list
```

### 6. History Blockchain

Untuk NIK spesifik:
```bash
python cli.py history --nik 3273010101990001
```

Untuk semua blok:
```bash
python cli.py history
```

### 7. Validasi Blockchain

```bash
python cli.py validate-chain
```

## 🧪 Testing

Jalankan script testing:

```bash
bash test_demo.sh
```

Script ini akan:
1. Tambah 3 data KTP
2. Verifikasi data
3. Update salah satu KTP
4. Tampilkan history
5. Validasi blockchain

## 🔐 Keamanan

### Hashing
- Menggunakan SHA-256 untuk membuat hash dari data KTP
- Hash disimpan di blockchain untuk verifikasi integritas
- Formula: `SHA256(NIK|NAMA|ALAMAT|TANGGAL_LAHIR)`

### Enkripsi
- Data KTP asli dienkripsi dengan AES-256 (Fernet)
- Encryption key disimpan di file `encryption.key`
- Data terenkripsi disimpan di `ktp_data.enc`

### Blockchain
- Setiap blok memiliki hash dari blok sebelumnya
- Proof of Work sederhana (2 leading zeros)
- Immutable audit trail untuk setiap perubahan

## 📊 Contoh Data Testing

### Genesis Block
```json
{
  "index": 0,
  "timestamp": 1700000000.0,
  "data": {
    "type": "genesis",
    "message": "KTP Blockchain Genesis Block",
    "created_at": "2024-01-01T00:00:00"
  },
  "previous_hash": "0",
  "hash": "00a7f3d2c1b4e5f6..."
}
```

### Block KTP
```json
{
  "index": 1,
  "timestamp": 1700000100.0,
  "data": {
    "type": "ADD_KTP",
    "nik": "3273010101990001",
    "hash": "a5f2d8c3b4e1f7a9...",
    "timestamp": "2024-01-01T10:00:00"
  },
  "previous_hash": "00a7f3d2c1b4e5f6...",
  "hash": "00b8e4d3c2a5f6g7..."
}
```

## 🎓 Technical Highlights (untuk Portfolio)

### 1. **Blockchain Implementation**
- Custom blockchain dengan genesis block
- Linked list structure dengan cryptographic hashing
- Proof of Work algorithm
- Chain validation

### 2. **Cryptography**
- SHA-256 untuk data integrity
- AES-256 encryption untuk data privacy
- Secure key management

### 3. **Data Management**
- Separated concerns (blockchain vs data storage)
- Encrypted local storage
- JSON serialization

### 4. **CLI Design**
- Clean command structure
- Argparse for argument parsing
- User-friendly output

### 5. **Audit Trail**
- Immutable history
- Timestamp tracking
- Change logging

## 🛠️ Pengembangan Lanjutan

Ide untuk improvement:
- [ ] Web interface dengan Flask/FastAPI
- [ ] Multi-node network simulation
- [ ] Consensus mechanism (PoS/PBFT)
- [ ] Smart contracts untuk automated verification
- [ ] REST API endpoints
- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Docker containerization
- [ ] Unit tests & integration tests

## 📝 License

MIT License - Free to use for portfolio and learning purposes

## 👨‍💻 Author

Project ini dibuat sebagai portfolio untuk posisi Blockchain Engineer. Mendemonstrasikan pemahaman tentang:
- Blockchain fundamentals
- Cryptographic hashing & encryption
- Data integrity & verification
- Audit trail systems
- CLI development

---

**Note**: Ini adalah implementasi educational/portfolio. Untuk production, pertimbangkan framework seperti Hyperledger Fabric atau Ethereum private network.