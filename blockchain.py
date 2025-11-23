import hashlib
import json
import time
from datetime import datetime
from typing import List, Dict, Optional

class Block:
    """Representasi satu blok dalam blockchain"""
    
    def __init__(self, index: int, timestamp: float, data: Dict, 
                 previous_hash: str, nonce: int = 0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()
    
    def calculate_hash(self) -> str:
        """Hitung hash blok menggunakan SHA256"""
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def mine_block(self, difficulty: int = 2):
        """Proof of Work sederhana"""
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
    
    def to_dict(self) -> Dict:
        """Convert block ke dictionary untuk serialization"""
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }
    
    @staticmethod
    def from_dict(block_dict: Dict) -> 'Block':
        """Create block dari dictionary"""
        block = Block(
            block_dict["index"],
            block_dict["timestamp"],
            block_dict["data"],
            block_dict["previous_hash"],
            block_dict["nonce"]
        )
        block.hash = block_dict["hash"]
        return block


class Blockchain:
    """Mini blockchain untuk menyimpan hash data KTP"""
    
    def __init__(self, difficulty: int = 2):
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.create_genesis_block()
    
    def create_genesis_block(self):
        """Buat genesis block (blok pertama)"""
        genesis_data = {
            "type": "genesis",
            "message": "KTP Blockchain Genesis Block",
            "created_at": datetime.now().isoformat()
        }
        genesis_block = Block(0, time.time(), genesis_data, "0")
        genesis_block.mine_block(self.difficulty)
        self.chain.append(genesis_block)
    
    def get_latest_block(self) -> Block:
        """Ambil blok terakhir dalam chain"""
        return self.chain[-1]
    
    def add_block(self, data: Dict) -> Block:
        """Tambah blok baru ke blockchain"""
        previous_block = self.get_latest_block()
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=data,
            previous_hash=previous_block.hash
        )
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        return new_block
    
    def is_chain_valid(self) -> bool:
        """Validasi integritas blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Cek hash blok current
            if current_block.hash != current_block.calculate_hash():
                return False
            
            # Cek link ke previous block
            if current_block.previous_hash != previous_block.hash:
                return False
        
        return True
    
    def get_blocks_by_nik(self, nik: str) -> List[Block]:
        """Ambil semua blok yang terkait dengan NIK tertentu"""
        blocks = []
        for block in self.chain:
            if block.data.get("nik") == nik:
                blocks.append(block)
        return blocks
    
    def get_latest_block_by_nik(self, nik: str) -> Optional[Block]:
        """Ambil blok terakhir untuk NIK tertentu"""
        blocks = self.get_blocks_by_nik(nik)
        return blocks[-1] if blocks else None
    
    def to_json(self) -> str:
        """Serialize blockchain ke JSON"""
        return json.dumps([block.to_dict() for block in self.chain], indent=2)
    
    def save_to_file(self, filename: str):
        """Simpan blockchain ke file"""
        with open(filename, 'w') as f:
            f.write(self.to_json())
    
    @staticmethod
    def load_from_file(filename: str) -> 'Blockchain':
        """Load blockchain dari file"""
        try:
            with open(filename, 'r') as f:
                chain_data = json.load(f)
            
            blockchain = Blockchain.__new__(Blockchain)
            blockchain.difficulty = 2
            blockchain.chain = [Block.from_dict(block_dict) for block_dict in chain_data]
            return blockchain
        except FileNotFoundError:
            return Blockchain()
    
    def display_chain(self):
        """Tampilkan seluruh blockchain"""
        print("\n" + "="*80)
        print("BLOCKCHAIN HISTORY")
        print("="*80)
        for block in self.chain:
            print(f"\nBlock #{block.index}")
            print(f"Timestamp: {datetime.fromtimestamp(block.timestamp).strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Previous Hash: {block.previous_hash}")
            print(f"Hash: {block.hash}")
            print(f"Nonce: {block.nonce}")
            print(f"Data: {json.dumps(block.data, indent=2)}")
            print("-"*80)