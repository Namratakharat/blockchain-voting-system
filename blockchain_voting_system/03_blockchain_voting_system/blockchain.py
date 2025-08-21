from __future__ import annotations
import time, json, hashlib
from typing import List, Dict, Any, Optional

class Block:
    def __init__(self, index: int, timestamp: float, transactions: List[Dict[str, Any]], previous_hash: str, nonce: int = 0):
        self.index = index
        self.timestamp = timestamp
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.nonce = nonce

    def compute_hash(self) -> str:
        block_string = json.dumps(self.__dict__, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self, difficulty: int = 4):
        self.unconfirmed_transactions: List[Dict[str, Any]] = []
        self.chain: List[Block] = []
        self.difficulty = difficulty
        self.create_genesis_block()

    def create_genesis_block(self) -> None:
        genesis_block = Block(0, time.time(), [], "0")
        self.proof_of_work(genesis_block)
        self.chain.append(genesis_block)

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    def proof_of_work(self, block: Block) -> str:
        prefix = "0" * self.difficulty
        while True:
            h = block.compute_hash()
            if h.startswith(prefix):
                return h
            block.nonce += 1

    def add_block(self, block: Block, proof: str) -> bool:
        if block.previous_hash != self.last_block.compute_hash():
            return False
        if not proof.startswith("0" * self.difficulty) or proof != block.compute_hash():
            return False
        self.chain.append(block)
        return True

    def mine(self, reward_address: str = "election-commission") -> Optional[Block]:
        if not self.unconfirmed_transactions:
            return None
        self.unconfirmed_transactions.append({
            "type": "reward",
            "recipient": reward_address,
            "amount": 1.0
        })
        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            transactions=self.unconfirmed_transactions.copy(),
            previous_hash=self.last_block.compute_hash()
        )
        proof = self.proof_of_work(new_block)
        if self.add_block(new_block, proof):
            self.unconfirmed_transactions.clear()
            return new_block
        return None
