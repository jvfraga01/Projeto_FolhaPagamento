# Relatório Final de Qualidade

Entregável 6.12 (Anexo I, item 14). Números copiados automaticamente das evidências por `05_Codigo_Fonte/atualizar_documentos.py`.

## 1. Situação dos requisitos
| Grupo | Situação | Evidência |
|---|---|---|
| RF001–RF009 (cliente) | Implementados; cálculo pelas fórmulas do T1 | CT001–CT021 |
| RF010–RF018, RF020, RF021 (equipe) | Implementados; funções extras aceitas em D2–D6 (29 e 30/10/2026) | `01_Requisitos/Registro_de_Aceite_de_Desvios.md` |
| RF019 (modo opcional de metas) | Implementado, desligado por padrão; aceito (D1) em 30/10/2026 | CT035, CT045, CT054, CT055 |
| RN001–RN018 | Implementadas; RN012 também no banco; RN005 só proíbe percentual negativo, sem teto de 100% (BUG009) | CT027, CT028, CT048, CT058 |
| RNF001 (interface) | Implementado; roteiro de usabilidade executado e aprovado em 24/11/2026 (MM02, `Testes_de_Aceitacao.md` seção C) | CT039 |
| RNF002–RNF005, RNF007 | Atendidos | CT024–CT033, CT040–CT042 |
| RNF006 (início simples e persistência) | Implementado; execução manual aprovada em 24/11/2026 (MM01, `Testes_de_Aceitacao.md` seção C) | CT037-A, CT037-M |
| RNF008 (cobertura ≥ 80%) | Atendido (valor na seção 3) | CT043 |
| RNF009 (Windows) | Verificado no Windows 11 | CT044 |

## 2. Matriz de rastreabilidade
`01_Requisitos/ERS.md`, seção "Matriz de Rastreabilidade" (requisito → caso de uso → módulo → caso de teste → status → aceite do cliente), mais a coluna de resultado dos casos em `04_Testes/Casos_de_Teste.md` e `09_Homologacao/Testes_de_Aceitacao.md`.

## 3. Resultados dos testes e métricas
Última execução: <!--A:testes-->74<!--/A--> testes, <!--A:resultado-->OK, nenhum teste falhou<!--/A-->, cobertura <!--A:cobertura-->92,4%<!--/A--> (<!--A:data-->17/11/2026 19:08<!--/A-->, <!--A:ambiente-->3.13.3 / Windows-11-10.0.26200-SP0<!--/A-->, executor <!--A:executor-->João Vitor Fraga<!--/A-->). Níveis de teste: `04_Testes/Relatorio_de_Testes.md`.

<!--AUTO:metricas-->
| Métrica (PGQ) | Meta | Resultado | Como foi calculado |
|---|---|---|---|
| Cobertura de testes | ≥ 80% | **92,4%** (meta atingida) | `coverage report`, 634 linhas, 48 sem cobertura (17/11/2026 19:08) |
| Testes automatizados | — | **74** executados: OK, nenhum teste falhou | `evidencias/saida_unittest.md` |
| Casos de teste planejados | — | **57** códigos em 59 linhas | `Casos_de_Teste.md` (57 Auto, 2 Manual) |
| Casos executados | — | **58** de 59 linhas | Auto executados na suíte + manuais com resultado em `Testes_de_Aceitacao.md` |
| Casos aprovados ÷ executados | ≥ 95% | **100,0%** (58/58) | Auto: todos os testes citados no caso passaram no log; manuais aprovados |
| Requisitos atendidos | 100% | **100,0%** (39/39 RF e RN) | RF/RN com ao menos um caso aprovado; sem caso aprovado: nenhum |
| Defeitos encontrados | acompanhar | **8** | `Registro_de_Defeitos.md` |
| Defeitos corrigidos | 100% dos críticos e altos | **7** de 8 | críticos/altos abertos: nenhum |
| Densidade de defeitos | acompanhar | **0,21** defeitos por requisito | defeitos ÷ 39 RF/RN |

```mermaid
pie title Situação dos casos de teste
    "Aprovados" : 58
    "Reprovados" : 0
    "Não executados" : 1
```
<!--/AUTO-->

Defeitos e demais métricas: `Metricas_e_Indicadores.md` e `Registro_de_Defeitos.md`.

## 4. Evidências
`04_Testes/evidencias/` (saída dos testes, cobertura, resumo), `Registro_de_Defeitos.md`, capturas dos testes manuais em `04_Testes/evidencias/Prints/`, `Relatorio_de_Revisao_Tecnica.md`, `Ata_de_Revisao_Tecnica_A1.md`, `Evidencia_Controle_de_Versao.md` e `Historico_Git.md`, aceite dos desvios em `01_Requisitos/evidencias/`, `09_Homologacao/Testes_de_Aceitacao.md`.

## 5. Conclusões
- O sistema segue as fórmulas do cliente, tem autorização verificada no backend e folha fechada imutável também no banco. A comissão não tem teto de 100%: só valores negativos são recusados (RN005, BUG009, CT058). O consolidador de métricas foi corrigido (BUG010, CT059) e as métricas desta página vêm da execução real dos testes.
- As metas do PGQ (cobertura, críticos e altos abertos = 0) são atendidas conforme a tabela da seção 3.
- Testes manuais: o MM01 (CT037-M) e o MM02 (CT039) foram executados e **aprovados** na rodada B de 24/11/2026, por integrantes da equipe, com contas e perfis registrados em `Testes_de_Aceitacao.md` seção C. Ressalvas: o perfil Colaborador (nível 3) tem evidência da rodada preliminar de 11/11/2026, e o MM01 foi feito com a versão 1.3, antes da correção do BUG009; a reexecução no pacote final está registrada na mesma seção.
- Homologação aceita por e-mail do professor em 25/11/2026 (22:26), para o commit `be6460a` (versão 1.3). A correção do BUG009 é posterior e está descrita em `09_Homologacao/Termo_de_Homologacao.md` (versão 1.3.1).
- Limitações: SQLite com poucas escritas simultâneas, sem bloqueio por tentativas de login, verificação apenas no Windows.
