import re
import time

import pandas as pd
from bs4 import BeautifulSoup as bs

from core.browser import BrowserManager
from database.db import add_product
from log import logger
from schema import Product


class MercadoLivre:
    BASE_URL = "https://www.mercadolivre.com.br"

    def __init__(self, browser: BrowserManager):
        self.page = browser.new_page()

    def open_page(self, url: str | None = None) -> None:
        self.page.goto(url or self.BASE_URL, wait_until="domcontentloaded")

    def write_search_term(self, term: str) -> None:
        self.page.wait_for_selector('input[name="as_word"]', timeout=10000)
        self.page.fill('input[name="as_word"]', term)

    def click_search_button(self) -> None:
        self.page.press(
            'button[type="submit"] > div[aria-label="Buscar"]',
            "Enter",
        )
        self.page.wait_for_selector(
            "ol.ui-search-layout"
        )
        time.sleep(3)

    def get_lesser_price(self) -> bool:
        self.page.wait_for_selector(
            'button[role="combobox"][aria-label="Mais relevantes"]', timeout=10000
        )
        self.page.click('button[role="combobox"][aria-label="Mais relevantes"]')
        self.page.wait_for_selector('li[data-key="price_asc"]', timeout=10000)
        self.page.click('li[data-key="price_asc"]')
        time.sleep(3)

        return self._validate_menor_preco_ativo()

    def _validate_menor_preco_ativo(self) -> bool:
        """Confirma se o filtro 'Menor preço' ficou aplicado (texto do combobox ou URL)."""
        url = self.page.url
        if re.search(r"PRICE_ASC|price_asc|OrderBy.*ASC", url, re.I):
            logger.info("Ordenação menor preço confirmada pela URL.")
            return True

        combobox = self.page.locator('button[role="combobox"]').first
        try:
            combobox.wait_for(state="visible", timeout=10000)
        except Exception as e:
            logger.error("Combobox de ordenação não encontrado após aplicar menor preço: %s", e)
            return False

        aria = (combobox.get_attribute("aria-label") or "").lower()
        text = (combobox.inner_text() or "").lower()
        if "menor" in aria or "menor" in text:
            logger.info("Ordenação menor preço confirmada no combobox.")
            return True

        logger.warning(
            "Não foi possível confirmar 'Menor preço'. aria-label=%r texto=%r url=%s",
            combobox.get_attribute("aria-label"),
            combobox.inner_text(),
            url,
        )
        return False

    def buscar_produtos(self, term: str, max_pages: int = 1) -> pd.DataFrame:
        self.open_page()
        self.write_search_term(term)
        self.click_search_button()
        if not self.get_lesser_price():
            logger.warning(
                "Continuando a extração sem confirmação de ordenação por menor preço."
            )

        rows: list[dict[str, object]] = []

        for page in range(1, max_pages + 1):
            print(f"Extraindo página {page}")

            html = self.page.content()
            soup = bs(html, "html.parser")

            # Um único <ol> agrupa todos os cards; os produtos são os <li> filhos.
            items = soup.select("ol.ui-search-layout > li.ui-search-layout__item")
            if not items:
                items = soup.select("ol.ui-search-layout > li")

            for item in items:
                name = item.select_one(
                    'h3.poly-component__title-wrapper'
                )
                price_tag = item.select_one(
                    'span.andes-money-amount__fraction[data-andes-money-amount-fraction="true"]')
                link_tag = item.select_one(
                    'a.poly-component__title'
                )

                if name and link_tag:
                    name_text = name.get_text(strip=True)
                    link = link_tag.get("href") or ""

                    try:
                        price_text = (
                            price_tag.get_text(strip=True).replace(".", "").replace(
                                ",", "."
                            )
                            if price_tag
                            else None
                        )
                        price = float(price_text) if price_text else None
                    except (TypeError, ValueError) as e:
                        price = None
                        logger.error(
                            "Erro ao extrair preço do produto %s: %s",
                            name_text,
                            e,
                        )

                    mktplace = "Mercado Livre"
                    add_product(
                        Product(
                            name=name_text,
                            price=price,
                            url=link,
                            mktplace=mktplace,
                        )
                    )
                    rows.append(
                        {
                            "name": name_text,
                            "price": price,
                            "url": link,
                            "mktplace": mktplace,
                        }
                    )

            if page < max_pages:
                try:
                    next_loc = self.page.locator(
                        'a.andes-pagination__link[data-andes-pagination-control="next"]'
                    )
                    if next_loc.count() > 0:
                        next_loc.first.click()
                        time.sleep(3)
                    else:
                        print("Não há mais páginas para extrair")
                        break
                except Exception as e:
                    logger.error("Erro ao extrair próxima página: %s", e)
                    break

        df = pd.DataFrame(rows)
        if df.empty:
            logger.warning("Nenhum produto extraído para o DataFrame.")
        else:
            with pd.option_context(
                "display.max_rows",
                len(df),
                "display.max_colwidth",
                60,
                "display.width",
                200,
                "display.precision",
                2,
            ):
                print(df.to_string(index=True))
        print(f"Total de produtos salvos: {len(df)}")
        return df
