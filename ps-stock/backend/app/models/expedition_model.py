from dataclasses import dataclass

@dataclass
class Expedition:
    id: int
    id_product: int
    type: int
    quantity: int
    name: str
    date_hours: str