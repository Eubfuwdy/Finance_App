def moeda(valor: float | None, prefixo="R$ ") -> str:
    if valor is None:
        return "-"
    return f"{prefixo}{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def porcentagem(valor: float | None) -> str:
    if valor is None:
        return "-"
    return f"{valor:.2f}%"