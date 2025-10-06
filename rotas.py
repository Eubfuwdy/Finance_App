import flet as ft
from telas.home import TelaHome
from telas.cotacoes import TelaCotacoes
from telas.cambio import TelaCambio
from telas.carteira import TelaCarteira

def construir_tela(page: ft.Page, nome: str) -> ft.Control:
    mapa = {
        "Home": TelaHome,
        "Cotacoes": TelaCotacoes,
        "Cambio": TelaCambio,
        "Carteira": TelaCarteira
    }
    cls = mapa.get(nome)
    return cls(page) if cls else ft.Text("Pagina nao encontrada.")