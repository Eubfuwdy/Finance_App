#telas/home.py
import flet as ft
from settings import PARES_CAMBIO, CRIPTO_TICKERS, COR_ALERTA, COR_OK
from dados.yf_dados import consultar_cambio, consultar_preco_ativo
from util.formatos import moeda, porcentagem

class TelaHome(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=12)
        self.page = page

        self.txt_usd = ft.Text("USD/BRL: ...")
        self.txt_eur = ft.Text("EUR/BRL: ...")
        self.txt_btc = ft.Text("BTC: ...")
        self.txt_eth = ft.Text("ETH: ...")

        self.btn_atualizar = ft.ElevatedButton("Atualizar", on_click=self._manipular_atualizacao)

        self.controls = [
            ft.Text("Resumo rápido", size=20, weight="bold"),
            ft.Row([self.txt_usd, self.txt_eur], wrap=True),
            ft.Row([self.txt_btc, self.txt_eth], wrap=True),
            self.btn_atualizar,
        ]

        self.inicializar_dados()

    # Retorno float ou dict
    def _extrair_preco(self, valor):
        if isinstance(valor, dict) and "preco" in valor:
            return valor["preco"]
        return valor
    
    def inicializar_dados(self):
        # Cambio (usa chave STRING "USD/BRL" e "EUR/BRL")
        usd = consultar_cambio(PARES_CAMBIO["USD/BRL"])
        eur = consultar_cambio(PARES_CAMBIO["EUR/BRL"])
        self.txt_usd.value = f"USD/BRL: {moeda(usd)}"
        self.txt_eur.value = f"EUR/BRL: {moeda(eur)}"

        # Criptos
        btc = self._extrair_preco(consultar_preco_ativo(CRIPTO_TICKERS["BTC"]))
        eth = self._extrair_preco(consultar_preco_ativo(CRIPTO_TICKERS["ETH"]))
        self.txt_btc.value = f"BTC (USD): {moeda(btc, '$ ')}"
        self.txt_eth.value = f"ETH (USD): {moeda(eth, '$ ')}"

        self.page.update()

    def _manipular_atualizacao(self, _):
        self.page.run_thread(self._atualizar_dados)

    def _atualizar_dados(self):
        # Padronizado com * para passar (base, cot) corretamente
        usd = consultar_cambio(*PARES_CAMBIO["USD/BRL"])
        eur = consultar_cambio(*PARES_CAMBIO["EUR/BRL"])
        self.txt_usd.value = f"USD/BRL: {moeda(usd)}"
        self.txt_eur.value = f"EUR/BRL: {moeda(eur)}"

        btc = self._extrair_preco(consultar_preco_ativo(CRIPTO_TICKERS["BTC"]))
        eth = self._extrair_preco(consultar_preco_ativo(CRIPTO_TICKERS["ETH"]))
        self.txt_btc.value = f"BTC (USD): {moeda(btc, '$ ')}"
        self.txt_eth.value = f"ETH (USD): {moeda(eth, '$ ')}"

        self.page.update()