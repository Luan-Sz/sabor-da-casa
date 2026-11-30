"""Testes funcionais de regressão para o protótipo Sabor da Casa.

Execução: python -m unittest discover -s qa/tests -v
Dep.: pip install playwright && python -m playwright install chromium
Para Chromium instalado no Linux: CHROMIUM_PATH=/usr/bin/chromium
"""
import os
from pathlib import Path
import unittest
from playwright.sync_api import sync_playwright

SITE_ROOT = Path(__file__).resolve().parents[2]
HTML = (SITE_ROOT / "index.html").read_text(encoding="utf-8").replace('<link rel="stylesheet" href="styles.css" />', "").replace('<script src="app.js" defer></script>', "")
CSS = (SITE_ROOT / "styles.css").read_text(encoding="utf-8")
JS = (SITE_ROOT / "app.js").read_text(encoding="utf-8")


class TestSaborDaCasa(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        browser_kwargs = {"headless": True, "args": ["--no-sandbox"]}
        if os.getenv("CHROMIUM_PATH"):
            browser_kwargs["executable_path"] = os.getenv("CHROMIUM_PATH")
        cls.browser = cls.pw.chromium.launch(**browser_kwargs)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def setUp(self):
        self.page = self.browser.new_page(viewport={"width": 1366, "height": 900}, locale="pt-BR")
        self.load_page()

    def load_page(self):
        self.page.set_content(HTML, wait_until="load")
        self.page.add_style_tag(content=CSS)
        self.page.add_script_tag(content=JS)

    def tearDown(self):
        self.page.close()

    def select_table(self, number):
        self.page.locator(f'#lista-mesas button[data-mesa="{number}"]').click()

    def add_draft(self, name, quantity=1):
        self.page.locator("#nome-item").fill(name)
        self.page.locator("#quantidade-item").fill(str(quantity))
        self.page.locator("#adicionar-item").click()

    def test_01_initial_state_has_12_tables_and_correct_occupancy(self):
        self.assertEqual(self.page.locator("#lista-mesas .table-card").count(), 12)
        self.assertEqual(self.page.locator("#total-mesas").inner_text(), "12")
        self.assertEqual(self.page.locator("#mesas-livres").inner_text(), "9")
        self.assertEqual(self.page.locator("#mesas-ocupadas").inner_text(), "3")
        for n in (2, 5, 9):
            self.assertIn("ocupada", self.page.locator(f'#lista-mesas [data-mesa="{n}"]').get_attribute("aria-label"))

    def test_02_select_occupied_table_shows_existing_orders(self):
        self.select_table(5)
        self.assertEqual(self.page.locator("#mesa-selecionada").inner_text(), "Mesa 05")
        self.assertEqual(self.page.locator("#situacao-mesa").inner_text(), "Ocupada")
        self.assertIn("Suco natural", self.page.locator("#pedidos-mesa").inner_text())

    def test_03_create_order_updates_table_and_history(self):
        self.add_draft("Prato executivo", 2)
        self.page.locator("#cadastrar-pedido").click()
        self.assertIn("Pedido #004 cadastrado", self.page.locator("#mensagem-formulario").inner_text())
        self.assertEqual(self.page.locator("#mesas-ocupadas").inner_text(), "4")
        self.assertIn("2 × Prato executivo", self.page.locator("#pedidos-mesa").inner_text())
        self.assertEqual(self.page.locator("#situacao-mesa").inner_text(), "Ocupada")

    def test_04_multiple_items_notes_and_remove_draft(self):
        self.add_draft("Suco", 2)
        self.add_draft("Sanduíche", 1)
        self.assertEqual(self.page.locator("#contador-itens").inner_text(), "2 itens")
        self.page.get_by_role("button", name="Remover Suco do pedido").click()
        self.assertEqual(self.page.locator("#contador-itens").inner_text(), "1 item")
        self.page.locator("#observacoes").fill("Sem cebola")
        self.page.locator("#cadastrar-pedido").click()
        history = self.page.locator("#pedidos-mesa").inner_text()
        self.assertIn("1 × Sanduíche", history)
        self.assertIn("Sem cebola", history)
        self.assertNotIn("Suco", history)

    def test_05_blank_name_is_rejected(self):
        self.page.locator("#nome-item").fill("   ")
        self.page.locator("#adicionar-item").click()
        self.assertEqual(self.page.locator("#nome-item").get_attribute("aria-invalid"), "true")
        self.assertIn("Informe o nome", self.page.locator("#mensagem-formulario").inner_text())
        self.assertEqual(self.page.locator("#contador-itens").inner_text(), "0 itens")

    def test_06_quantity_below_minimum_is_rejected(self):
        self.add_draft("Café", 0)
        self.assertIn("entre 1 e 99", self.page.locator("#mensagem-formulario").inner_text())
        self.assertEqual(self.page.locator("#contador-itens").inner_text(), "0 itens")

    def test_07_quantity_above_maximum_is_rejected(self):
        self.add_draft("Café", 100)
        self.assertIn("entre 1 e 99", self.page.locator("#mensagem-formulario").inner_text())
        self.assertEqual(self.page.locator("#contador-itens").inner_text(), "0 itens")

    def test_08_quantity_decimal_is_rejected(self):
        self.add_draft("Café", 1.5)
        self.assertIn("entre 1 e 99", self.page.locator("#mensagem-formulario").inner_text())

    def test_09_submit_without_items_is_rejected(self):
        self.page.locator("#cadastrar-pedido").click()
        self.assertIn("Adicione pelo menos um item", self.page.locator("#mensagem-formulario").inner_text())

    def test_10_refresh_discards_orders_in_temporary_prototype(self):
        self.add_draft("Café", 1)
        self.page.locator("#cadastrar-pedido").click()
        self.assertEqual(self.page.locator("#mesas-ocupadas").inner_text(), "4")
        self.page.close()
        self.page = self.browser.new_page(viewport={"width": 1366, "height": 900}, locale="pt-BR")
        self.load_page()
        self.assertEqual(self.page.locator("#mesas-ocupadas").inner_text(), "3")
        self.assertEqual(self.page.locator("#situacao-mesa").inner_text(), "Livre")

    def test_11_html_is_rendered_as_plain_text_not_executed(self):
        payload = '<img src=x onerror="window.__xss = 1">'
        self.add_draft(payload, 1)
        self.page.locator("#cadastrar-pedido").click()
        self.assertIn(payload, self.page.locator("#pedidos-mesa").inner_text())
        self.assertIsNone(self.page.evaluate("window.__xss ?? null"))
        self.assertEqual(self.page.locator("#pedidos-mesa img").count(), 0)

    def test_12_mobile_layout_has_no_horizontal_overflow(self):
        self.page.set_viewport_size({"width": 390, "height": 844})
        self.assertLessEqual(self.page.evaluate("document.documentElement.scrollWidth"), 390)
        self.assertEqual(self.page.locator("#lista-mesas .table-card").count(), 12)


if __name__ == "__main__":
    unittest.main()
