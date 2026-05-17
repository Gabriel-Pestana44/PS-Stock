from core.database import Database

from repositories.product_repository import ProductRepository

db = Database()

product_repository = ProductRepository(db)

product_repository.create_table()
product_repository.create_indexes()

print("Backend iniciado.")