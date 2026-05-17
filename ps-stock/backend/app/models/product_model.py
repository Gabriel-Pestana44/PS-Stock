from dataclasses import dataclass

@dataclass
class Product:
    id: int
    name: str
    current_quantity: int
    qnt_minimum: int
    is_active: int