from dataclasses import dataclass
import hashlib, json
from typing import Dict, List

@dataclass
class Entry:
    tx_id: str
    debit_account: str
    credit_account: str
    amount: int
    prev_hash: str
    tx_hash: str

class DoubleEntryLedger:
    def __init__(self) -> None:
        self.balances: Dict[str, int] = {}
        self.entries: List[Entry] = []

    def post(self, tx_id: str, debit: str, credit: str, amount: int) -> Entry:
        if amount <= 0 or self.balances.get(debit, 0) < amount:
            raise ValueError("Invalid amount or insufficient balance")
        prev_hash = self.entries[-1].tx_hash if self.entries else "GENESIS"
        payload = json.dumps({"tx_id": tx_id, "debit": debit, "credit": credit, "amount": amount, "prev_hash": prev_hash}, sort_keys=True)
        tx_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        self.balances[debit] = self.balances.get(debit, 0) - amount
        self.balances[credit] = self.balances.get(credit, 0) + amount
        entry = Entry(tx_id, debit, credit, amount, prev_hash, tx_hash)
        self.entries.append(entry)
        return entry

    def verify_chain(self) -> bool:
        prev = "GENESIS"
        for e in self.entries:
            if e.prev_hash != prev:
                return False
            payload = json.dumps({"tx_id": e.tx_id, "debit": e.debit_account, "credit": e.credit_account, "amount": e.amount, "prev_hash": e.prev_hash}, sort_keys=True)
            if hashlib.sha256(payload.encode("utf-8")).hexdigest() != e.tx_hash:
                return False
            prev = e.tx_hash
        return True
