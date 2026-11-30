# Projeto_FolhaPagamento

Sistema de Folha de Pagamento desenvolvido para o Trabalho Integrador (A1 e A3) da unidade curricular
**Garantia da Qualidade de Software**.

**Equipe:** João Vitor Fraga, Pedro Kolling, Yuri Soares e Luiggi Bortolini · **Versão:** 1.3.1 (A3) · **Linguagem:** Python 3 + Flask + SQLite

## Como usar (resumo)
1. Instale o Python 3.10+ (python.org), marcando "Add Python to PATH".
2. Dê dois cliques em `05_Codigo_Fonte/run.py` (ou execute `python 05_Codigo_Fonte/run.py`).
3. Entre com matrícula **1** e senha **01012000** e troque a senha no menu.

Comandos de terminal, requisitos e solução de problemas: [`05_Codigo_Fonte/INSTALACAO.md`](05_Codigo_Fonte/INSTALACAO.md).


## Estrutura de entrega
| Pasta | Conteúdo | Entrega |
|---|---|---|
| `01_Requisitos` | Documento de Visão, ERS (com rastreabilidade), Registro de Aceite de Desvios | A1 |
| `02_Analise` | Casos de Uso, diagramas UML | A1 |
| `03_Projeto` | Arquitetura, planejamento (EAP, cronograma, responsabilidades) | A1 |
| `04_Testes` | Plano de Testes, Casos de Teste (59) | A1 |
| `05_Codigo_Fonte` | Sistema, testes automatizados, instruções | A1 (estrutura) / A3 |
| `06_Banco_Dados` | Script do banco | A3 |
| `07_Executavel` | Dispensado pelo professor (ver README da pasta) | A3 |
| `08_Manuais` | Manual do usuário e técnico | A3 |
| `09_Homologacao` | Testes de aceitação e termo | A3 |
| `10_Qualidade` | PGQ (A1); defeitos, métricas e relatório final (A3) | A1 / A3 |
| `11_Apresentacao` | Dispensada pelo professor (ver Registro de Aceite de Desvios); pasta removida | A3 |

Os diagramas estão em **Mermaid** (aparecem prontos no GitHub e no VS Code com a extensão Markdown Preview Mermaid).

## Repositório e histórico
- URL do repositório: https://github.com/jvfraga01/Projeto_FolhaPagamento.git
- Tags de entrega: `v1.2-A1` (A1), `v1.3-A3` (A3, homologada em 25/11/2026) e `v1.3.1-A3` (A3 final, com a correção do BUG009)
- Evidência do histórico (log, autores, datas, tags): [`10_Qualidade/Evidencia_Controle_de_Versao.md`](10_Qualidade/Evidencia_Controle_de_Versao.md)

## Regra de cálculo
O sistema calcula pelas fórmulas do cliente: comissionado = salário base + vendas × percentual; por produção = salário base + quantidade × valor unitário. Metas, progressão e teto são um regime **opcional** (`REGIME_METAS=1`), desligado por padrão e aceito pelo cliente em 30/10/2026. Ver `01_Requisitos/Registro_de_Aceite_de_Desvios.md`.

## Testes
```bash
cd 05_Codigo_Fonte
python -m unittest discover -v
```
