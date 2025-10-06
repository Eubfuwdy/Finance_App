import flet as ft
from settings import APP_NOME
from rotas import construir_tela

PAGINAS = ["Home", "Cotacoes", "Cambio", "Carteira"]

def main(page: ft.Page):
    page.title = APP_NOME
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 16
    page.window_width = 1080
    page.window_height = 720

    titulo = ft.Text(APP_NOME, size=22, weight=ft.FontWeight.BOLD)
    nav = ft.Tabs(
        tabs=[ft.Tab(text=p) for p in PAGINAS],
        selected_index=0,
        on_change=lambda e: trocar(e.control.tabs[e.control.selected_index].text),
        expand=1
    )

    # funciona como uma caixa ou um envoltório que pode 
    # conter outros elementos (como texto, botões ou gráficos
    conteudo = ft.Container(expand=True)

    def trocar(nome_pagina: str):
        conteudo.content = construir_tela(page, nome_pagina)
        page.update()

    page.add(ft.Column([titulo, nav, conteudo], expand=True))
    trocar("Home")

ft.app(target=main)