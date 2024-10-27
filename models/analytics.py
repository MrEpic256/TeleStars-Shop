from dataclasses import dataclass
from typing import Dict, List, Any
from datetime import datetime
from collections import defaultdict

@dataclass
class ItemStats:
    item_id: str
    item_name: str
    total_sales: int
    total_revenue: int
    
@dataclass
class SalesAnalytics:
    total_revenue: int
    total_transactions: int
    items_sold: Dict[str, ItemStats]
    
    @classmethod
    def generate_from_transactions(cls, transactions: List[Dict[str, Any]]) -> 'SalesAnalytics':
        total_revenue = 0
        items_sold: Dict[str, Dict[str, Any]] = defaultdict(
            lambda: {"count": 0, "revenue": 0, "name": ""}
        )
        
        for tx in transactions:
            total_revenue += int(tx["price"])
            item_id = str(tx["item_id"])
            items_sold[item_id]["count"] += 1
            items_sold[item_id]["revenue"] += int(tx["price"])
            items_sold[item_id]["name"] = str(tx["item_name"])
        
        item_stats = {
            item_id: ItemStats(
                item_id=item_id,
                item_name=str(stats["name"]),
                total_sales=int(stats["count"]),
                total_revenue=int(stats["revenue"])
            )
            for item_id, stats in items_sold.items()
        }
        
        return cls(
            total_revenue=total_revenue,
            total_transactions=len(transactions),
            items_sold=item_stats
        )
