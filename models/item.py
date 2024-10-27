from dataclasses import dataclass
from typing import Dict

@dataclass
class Item:
    id: str
    name: str
    price: int
    description: str

    @classmethod
    def from_dict(cls, id: str, data: Dict):
        return cls(
            id=id,
            name=data["name"],
            price=data["price"],
            description=data["description"]
        )

    def to_dict(self) -> Dict:
        return {
            "name": self.name,
            "price": self.price,
            "description": self.description
        }
