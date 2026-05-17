class ProductRepository:

    def __init__(self, db):
        self.db = db

    def create_table(self):

        query = """
        CREATE TABLE IF NOT EXISTS products(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            current_quantity INTEGER DEFAULT 0,
            qnt_minimum INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1
        )
        """

        self.db.cursor.execute(query)
        self.db.commit()

    def create_indexes(self):

        query = """
        CREATE INDEX IF NOT EXISTS idx_product_name
        ON products(name)
        """

        self.db.cursor.execute(query)
        self.db.commit()

    def add_product(
        self,
        name,
        quantity,
        qnt_minimum
    ):

        try:

            query = """
            INSERT INTO products
            (
                name,
                current_quantity,
                qnt_minimum,
                is_active
            )
            VALUES (?, ?, ?, 1)
            """

            self.db.cursor.execute(
                query,
                (name, quantity, qnt_minimum)
            )

            self.db.commit()

            return True

        except Exception as e:
            print(e)
            return False

    def get_all_products(self):

        query = """
        SELECT *
        FROM products
        WHERE is_active = 1
        """

        self.db.cursor.execute(query)

        return self.db.cursor.fetchall()
        