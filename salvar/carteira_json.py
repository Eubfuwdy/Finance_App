import json
from pathlib import Path
from typing import Any

def _iniciar_padrao():
    # Estrutura vazia da carteira
    return []

def carregar(caminho_arquivo: str) -> list:
    p = Path(caminho_arquivo)
    p.parent.mkdir(parents=True, exist_ok=True)

    if not p.exists() or p.stat().st_size == 0:
        dados = _iniciar_padrao()
        p.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
        return dados
    
    try: 
        with p.open("r", encoding="utf-8") as f:
            dados = json.load(f)
        if isinstance(dados, list):
            return dados
        return _iniciar_padrao()
    except json.JSONDecodeError:
        backup = p.with_suffix(p.suffix + ".corrompido.bak")
        try:
            p.replace(backup)
        except Exception:
            pass
        dados = _iniciar_padrao()
        p.write_text(json.dumps(dados, ensure_ascii=False, indetny=2), encoding="utf-8")
        return dados
    

def salvar(caminho_arquivo: str, dados: Any) -> None:
    p = Path(caminho_arquivo)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)




"""
def _garantir_arquivo(caminho: Path):
    caminho.parent.mkdir(parents=True, exist_ok=True)
    if not caminho.exists():
        caminho.write_text(json.dumps({"tickers":[]}, ensure_ascii=False), encoding="utf-8")

def carregar(caminho: Path) -> list[str]:
    _garantir_arquivo(caminho)
    data = json.loads(caminho.read_text(encoding="utf-8"))
    return data.get("tickers", [])

def salvar(caminho: Path, tickers: list[str]):
    _garantir_arquivo(caminho)
    caminho.write_text(json.dumps({"tickers": tickers}, ensure_ascii=False, indent=2), encoding="utf-8") 
"""