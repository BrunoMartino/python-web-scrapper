import sqlite3
from datetime import datetime
from pathlib import Path

from schema import Product

DB_PATH = Path("database/scrapper.db")


def init_db() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          name TEXT NOT NULL,
          price REAL,
          url TEXT NOT NULL,
          mktplace TEXT NOT NULL,
          created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    conn.commit()
    conn.close()
    print("Banco de dados SQLite criado/inicializado")


def add_product(product: Product) -> None:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO products (name, price, url, mktplace, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            product.name,
            product.price,
            product.url,
            product.mktplace,
            datetime.now().isoformat(),
        ),
    )
    conn.commit()
    conn.close()
    print(f"Produto {product.name} adicionado com sucesso")
