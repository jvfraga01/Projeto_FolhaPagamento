"""Monta os ZIPs da entrega SEM banco, chave secreta nem arquivos temporários.

Uso (na raiz do projeto, depois de rodar gerar_cobertura.py e verificar_entrega.py):   python empacotar_entrega.py
Gera, nesta ordem:
  07_Executavel/Projeto_FolhaPagamento_Executavel.zip   pacote pronto para uso (código, banco, manuais, README)
  ../<pasta>_v1.3.1-A3.zip                              projeto completo para enviar ao avaliador (inclui o ZIP acima)
O ZIP de 07_Executavel é refeito SEMPRE aqui, a partir do código atual, para nunca ficar com versão antiga.
Fora dos ZIPs: .git, instance/ (banco e secret.key), htmlcov/, .coverage, __pycache__/, .venv/, *.pyc, *.db.
"""
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
NOME = RAIZ.name
VERSAO = "v1.3.1-A3"
EXE_ZIP = RAIZ / "07_Executavel" / "Projeto_FolhaPagamento_Executavel.zip"
EXE_PASTAS = ("05_Codigo_Fonte", "06_Banco_Dados", "08_Manuais")
EXE_ARQUIVOS = ("README.md",)
PASTAS_FORA = {".git", "instance", "htmlcov", "__pycache__", ".venv", ".pytest_cache"}
ARQUIVOS_FORA = {".coverage", "secret.key"}
SUFIXOS_FORA = {".pyc", ".db", ".zip"}


def incluir(caminho: Path) -> bool:
    partes = set(caminho.relative_to(RAIZ).parts)
    if caminho == EXE_ZIP:  # o único ZIP que vai dentro do pacote completo
        return True
    return (caminho.is_file() and not (partes & PASTAS_FORA) and caminho.name not in ARQUIVOS_FORA
            and caminho.suffix not in SUFIXOS_FORA)


def zipar(destino: Path, arquivos, prefixo: str):
    destino.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(arquivos):
            z.write(f, f"{prefixo}/{f.relative_to(RAIZ).as_posix()}")
    print(f"[ok] {destino}  ({len(arquivos)} arquivos)")


def indevidos(zip_path: Path):
    return [n for n in zipfile.ZipFile(zip_path).namelist()
            if set(n.split("/")) & (PASTAS_FORA | ARQUIVOS_FORA) or n.endswith((".db", ".pyc"))]


def main():
    # 1) pacote executável (sempre refeito)
    exe = [p for pasta in EXE_PASTAS for p in (RAIZ / pasta).rglob("*") if incluir(p) and p != EXE_ZIP]
    exe += [RAIZ / a for a in EXE_ARQUIVOS]
    if EXE_ZIP.exists():
        EXE_ZIP.unlink()
    zipar(EXE_ZIP, exe, "Projeto_FolhaPagamento")

    # 2) projeto completo
    todos = [p for p in RAIZ.rglob("*") if incluir(p)]
    completo = RAIZ.parent / f"{NOME}_{VERSAO}.zip"
    zipar(completo, todos, NOME)

    ruins = indevidos(EXE_ZIP) + indevidos(completo)
    if ruins:
        print("ERRO: arquivos indevidos nos pacotes:", ruins)
        return 1
    print("Conferência: nenhum banco, chave secreta ou arquivo temporário nos pacotes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
