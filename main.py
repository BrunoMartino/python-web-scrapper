from core.browser import BrowserManager
from database.db import init_db
from log import logger

from sites.mercado import MercadoLivre


def main() -> None:
    init_db()

    termo = input("Termo de busca: ").strip()
    if not termo:
        logger.error("Termo de busca não pode ser vazio")
        return

    with BrowserManager(headless=True) as browser:
        ml = MercadoLivre(browser)
        ml.buscar_produtos(termo, max_pages=1)


if __name__ == "__main__":
    main()
