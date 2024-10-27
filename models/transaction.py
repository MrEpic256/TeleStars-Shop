from dataclasses import dataclass
from typing import Dict
from datetime import datetime

@dataclass
class Transaction:
    id: str
    user_id: int
    item_id: str
    item_name: str
    price: int
    timestamp: datetime

    @classmethod
    def from_dict(cls, id: str, data: Dict):
        return cls(
            id=id,
            user_id=data["user_id"],
            item_id=data["item_id"],
            item_name=data["item_name"],
            price=data["price"],
            timestamp=datetime.fromtimestamp(data["timestamp"])
        )

    def to_dict(self) -> Dict:
        return {
            "user_id": self.user_id,
            "item_id": self.item_id,
            "item_name": self.item_name,
            "price": self.price,
            "timestamp": self.timestamp.timestamp()
        }
