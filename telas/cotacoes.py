import flet as ft
from dados.yf_dados import consultar_preco_ativo, consultar_info_basica, consultar_historico
from util.formatos import moeda, porcentagem

class TelaCotacoes(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=10)
        self.page = page
        self.inp = ft.TextField(label="Ticker (ex: PETR4.SA, AAPL, BTC-USD)", dense=True)
        self.btn = ft.ElevatedButton("Buscar", on_click=self._buscar)

        self.txt_nome = ft.Text("")
        self.txt_preco = ft.Text("", size=18, weight=ft.FontWeight.BOLD)
        self.txt_linha = ft.Text("") # abertur, max, min, var%

        # placeholder grafico (Plotly)
        self.graf_box = ft.Container(ft.Text("Grafico (em breve)"), height=180, bgcolor=ft.Colors.GREY)

        self.seletor_periodo = ft.SegmentedButton(
            selected={"1d"}, segments=[ft.Segment("1d"), ft.Segment("5d"), ft.Segment("1mo"), ft.Segment("1y")]
        )
        self.seletor_intervalo = ft.SegmentedButton(
            selected={"1d"}, segments=[ft.Segment("1m"), ft.Segment("15m"), ft.Segment("1d"), ft.Segment("1wk")]
        )

        self.controls = [
            ft.Row([self.inp, self.btn]),
            self.txt_nome, self.txt_preco, self.txt_linha,
            ft.Row([ft.Text("Periodo: "), self.seletor_periodo, ft.Text("Intervalo:"), self.seletor_intervalo]),
            self.graf_box,
        ]

    def _buscar(self, _):
        t = (self.inp.value or "").strip()
        if not t:
            self.page.snack_bar = ft.SnackBar(ft.Text("Digite o codigo do ativo (ticker)")); self.page.snack_bar.open=True; self.page.update(); return
        self.page.run_thread(self._buscar_thread, t)

    def _buscar_thread(self, ticker):
        info = consultar_info_basica(ticker)
        preco = consultar_preco_ativo(ticker)
        self.txt_nome.value = f"{info.get('nome')}  •  {ticker}"
        self.txt_preco.value = f"Preço: {moeda(preco.get('preco'), '$ ' if preco.get('moeda')=='USD' else 'R$ ')}"
        self.txt_linha.value = (
            f"Abertura: {moeda(preco.get('abertura'))} | Max: {moeda(preco.get('max'))} | "
            f"Min: {moeda(preco.get('min'))} | Var: {porcentagem(preco.get('variacao_percentual'))}"
        )

        # Carregar historico
        periodo = next(iter(self.seletor_periodo.selected))
        intervalo = next(iter(self.seletor_intervalo.selected))
        _ = consultar_historico(ticker, periodo=periodo, intervalo=intervalo)

        self.page.update()