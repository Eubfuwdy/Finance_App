import flet as ft
from dados.yf_dados import consultar_cambio

class TelaCambio(ft.Column):
    def __init__(self, page: ft.Page):
        super().__init__(spacing=10)
        self.page = page

        self.inp_valor = ft.TextField(label="Valor", value="1000", dense=True)
        self.dd_origem = ft .Dropdown(label="De", options=[ft.dropdown.Option("BRL"), ft.dropdown.Option("USD"), ft.dropdown.Option("EUR")], value="BRL")
        self.dd_destino = ft .Dropdown(label="Para", options=[ft.dropdown.Option("BRL"), ft.dropdown.Option("USD"), ft.dropdown.Option("EUR")], value="USD")
        self.btn_conversor = ft.ElevatedButton("Converter", on_click=self._converter)
        self.txt_resultado = ft.Text("Resultado: -", size=16, weight=ft.FontWeight.BOLD)

        self.controls = [
            ft.Text("Conversor de Moedas", size=18, weight=ft.FontWeight.BOLD),
            ft.Row([self.inp_valor, self.dd_origem, self.dd_destino, self.btn_conversor], wrap=True),
            self.txt_resultado
        ]

    def _taxa(self, de: str, para: str) -> float | None:
        if de == para: return 1.0
        mapa = {
            ("USD","BRL"): "USDBRL=X",
            ("EUR","BRL"): "EURBRL=X",
            ("BRL","USD"): "BRLUSD=X",
            ("BRL","EUR"): "BRLEUR=X",
            ("USD","EUR"): "USDEUR=X",
            ("EUR","USD"): "EURUSD=X",
        }
        simbolo = mapa.get((de, para))
        return consultar_cambio(simbolo) if simbolo else None
    
    def _converter(self, _):
        try:
            valor = float(self.inp_valor.value.replace(",", "."))
        except ValueError:
            self.page.snack_bar = ft.SnackBar(ft.Text("Valor invalido")); self.page.snack_bar.open=True; self.page.update(); return
        de = self.dd_origem.value; para = self.dd_destino.value
        taxa = self._taxa(de, para)
        if taxa is None:
            self.txt_resultado.value = "Resultado: -"
        else:
            self.txt_resultado.value = f"Resultado: {valor*taxa:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + f" {para}"
        self.page.update()