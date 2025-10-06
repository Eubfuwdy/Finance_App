from pathlib import Path

APP_NOME = "Finance App"
COR_PRIMARIA = "#1e293b"     # slate-800
COR_SUAVE = "#334155"        # slate-700 -> se quiser usar como "cor_suave"
COR_TEXTO = "#e2e8f0"        # slate-200
COR_OK = "#16a34a"           # verde
COR_ALERTA = "#ef4444"       # vermelho

# Pastas
APP_NOME = "Cotações Financeiras"
BASE_DIR = Path(__file__).resolve().parent
ARQ_CARTEIRA = BASE_DIR / "data" / "carteira.json"

# Pares de cânbio principais parar o dashboard
PARES_CAMBIO = {
    "USD/BRL": ("USD", "BRL"),
    "EUR/BRL": ("EUR", "BRL"),
}

CRIPTO_TICKERS = {
    "BTC": "BTC-USD",
    "ETH": "ETH-USD",
}