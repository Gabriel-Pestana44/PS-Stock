import sqlite3

class Database:
    def __init__(self):
        self.connection = sqlite3.connect(
            "almoxerifado.db",
            check_same_thread=False
        )

        self.cursor = self.connection.cursor()

        # OTIMIZAÇÕES SQLITE
        self.cursor.execute("PRAGMA journal_mode=WAL")
        self.cursor.execute("PRAGMA synchronous=NORMAL")
        self.cursor.execute("PRAGMA mmap_size=300000000")

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()