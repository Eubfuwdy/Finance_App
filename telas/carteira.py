import flet as ft
from settings import ARQ_CARTEIRA
from salvar.carteira_json import carregar, salvar
from dados.yf_dados import consultar_preco_ativo
from util.formatos import moeda, porcentagem

class TelaCarteira(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=10)
        self.page = page
        self.inp = ft.TextField(label="Ticker (ex: PETRA4.SA, AAPL)", dense=True)
        self.btn_add = ft.ElevatedButton("Salvar Empresa", on_click=self._adicionar)
        self.tabela = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Ticker")),
                ft.DataColumn(ft.Text("Preço")),
                ft.DataColumn(ft.Text("Max")),
                ft.DataColumn(ft.Text("Min")),
                ft.DataColumn(ft.Text("Variação")),
                ft.DataColumn(ft.Text("Ações")),
            ],
            rows=[]
        )

        self.controls = [
            ft.Text("Minha Carteira", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([self.inp, self.btn_add]),
            self.tabela,
            ft.ElevatedButton("Atualizar Dados", on_click=self._atulizar_dados),
            ft.Text("Grafico de tendencia", italic=True, color=ft.Colors.GREY),
        ]

        self._tickers = carregar(ARQ_CARTEIRA)
        self._atualizar_tabela()

    def _adicionar(self, _):
        t = (self.inp.value or "").strip()
        if not t: return 
        if t not in self._tickers:
            self._tickers.append(t)
            salvar(ARQ_CARTEIRA, self._tickers)
            self._atualizar_tabela()
        self.inp.value = ""
        self.page.update()

    def _remover(self, ticker: str):
        if ticker in self._tickers:
            self._tickers.remove(ticker)
            salvar(ARQ_CARTEIRA, self._tickers)
            self._atualizar_tabela()
            self.page.update()

    def _atualizar_tabela(self):
        linhas = []
        for t in self._tickers:
            p = consultar_preco_ativo(t)
            linhas.append(
                ft.DataRow(cells=[
                    ft.DataCell(ft.Text(t)),
                    ft.DataCell(ft.Text(moeda(p.get("preco")))),
                    ft.DataCell(ft.Text(moeda(p.get("max")))),
                    ft.DataCell(ft.Text(moeda(p.get("min")))),
                    ft.DataCell(ft.Text(moeda(p.get("varia")))),
                    ft.DataCell(ft.IconButton(icon=ft.Icons.DELETE, tooltip="Remover", on_click=lambda e, tt=t: self._remover(tt))),
                ])
            )
        self.tabela.rows = linhas

    def _atulizar_dados(self, _):
        self.page.run_thread(self._atualizar_tabela)
        self.page.update()