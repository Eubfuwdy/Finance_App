import yfinance as yf
import pandas as pd

# No mercdo financeiro, um "pair" é usado para cotar o valor de uma moeda
# em relacao a outra.
# Se a funcao é para cambio, o "simbolo_pair" é uma string que combina o codigo da Moeda Base
# com o codigo da Moeda Cotacao.
# A funcao usa o "simbolo_pair" para criar o objeto "yf.Tickr", que é a chave para buscar os dados no Yahoo Finance.

def consultar_cambio(simbolo_pair: str) -> float | None:
    """Exemplo: 'USDBRL = X' -> ultimo preco"""
    try:
        t = yf.Ticker(simbolo_pair)
        info = getattr(t, "fast_info", None) or {}
        last = info.get("last_price")
        return float(info.get("last_price")) if info else None
    except Exception:
        return None

def consultar_preco_ativo(ticker: str) -> dict:
    """Retorna preco atual e dia (baertura, max, min, var%)"""
    # tk - ticker
    # fi - fast info
    # prev - armazena o Preço de Fechamento do Dia Anterior.
    # varpct - variacao percentual
    try:
        tk = yf.Ticker(ticker)
        fi = tk.fast_info
        if not fi:
            return {}
        last = float(fi.get("last_price")) if fi.get("last_price") is not None else None
        open = float(fi.get("open")) if fi.get("open") is not None else None
        high = float(fi.get("day_high")) if fi.get("day_high") is not None else None
        low = float(fi.get("day_low")) if fi.get("day_low") is not None else None
        prev = float(fi.get("previous_close")) if fi.get("previous_close") is not None else None
        varpct = ((last - prev) / prev * 100) if (last is not None and prev not in (None, 0)) else None
        return {
            "preco": last, "abertura": open, "max": high, "min": low,
            "fechamento_anterior": prev, "variacao_percentual": varpct,
            "moeda": fi.get("currency"),
        }
    except Exception:
        return {}
    
def consultar_info_basica(ticker:str) -> dict:
    """Nome e setor quando disponivel (ações). Para cripto, pode vir vazio."""
    try:
        tk = yf.Ticker(ticker)
        info = tk.info or {}
        return {
            "nome": info.get("longName") or info.get("shortName") or ticker,
            "setor": info.get("sector"),
            "dividendos": info.get("lastDividenddate"),
        }
    except Exception:
        return {"nome": ticker}
    
def consultar_historico(ticker: str, periodo: str = "1mo", intervalo: str = "1d") -> pd.DataFrame | None:
    """Periodo: 1d,5d,1mo,3mo,6mo,1y,5y; intervalo: 1m,2m,5m,15,1h,1d,1wk,1mo"""
    try:
        df = yf.download(ticker, period=periodo, interval=intervalo, progress=False, auto_adjust=True)
        if isinstance(df,pd.DataFrame) and not df.empty:
            return df
        return None
    except Exception:
        return None