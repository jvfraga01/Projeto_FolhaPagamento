# Termo de Homologação

Entregável 6.11 (Anexo I, item 13). 

| Campo | Valor |
|---|---|
| Projeto | Sistema de Folha de Pagamento (Grupo 10) |
| Versão homologada | 1.3 (A3), tag `v1.3-A3` |
| Commit | `be6460a` (citado no e-mail como `be6460`) |
| Data do commit homologado | 25/11/2026 21:47:11 -0300 |
| Resultado informado no pedido | 74 testes automatizados OK, cobertura 92,4% (arredondada para 92% no e-mail), critérios de aceitação AC01 a AC06 aprovados |
| Data da homologação (resposta do professor) | 25/11/2026 22:26 |
| Cliente / responsável | Prof. Paulo Cesar Furlanetto Marques |
| Equipe | João Vitor Fraga, Pedro Kolling, Yuri Soares e Luiggi Bortolini |
| Meio do aceite | E-mail do professor, em resposta ao pedido de 25/11/2026 21:56 |
| Evidência | `09_Homologacao/evidencias/resposta_professor_email_2026-11-25.pdf` |
| Ressalvas | Nenhuma informada pelo professor |

O commit seguinte apenas registra esta resposta.

## Declaração
O cliente declara que recebeu o Sistema de Folha de Pagamento identificado acima e que verificou o atendimento aos requisitos do cliente (T1) pelos critérios de aceitação da seção 9, com cenário, resultado esperado, resultado obtido e situação final registrados em `09_Homologacao/Testes_de_Aceitacao.md`. O aceite foi dado por e-mail em 25/11/2026 (22:26), guardado como evidência, e a decisão está marcada abaixo.

## Decisão (marcar uma)
- [x] Homologado
- [ ] Homologado com Ressalvas
- [ ] Não Homologado

## Alteração posterior à homologação
O aceite do professor (25/11/2026, 22:26) refere-se ao commit `be6460a` (versão 1.3, tag `v1.3-A3`). Depois dele, a avaliação final de 26/11/2026 apontou dois defeitos, corrigidos na versão 1.3.1:

| Item | Valor |
|---|---|
| Defeito 1 | BUG009: `parse_percentual` recusava comissão acima de 100%, regra que não existe no T1 (RN005 só proíbe negativos) |
| Correção 1 | `app/regras.py` (teto removido), teste de regressão CT058 (`ComissaoSemTetoTest`) e documentos atualizados |
| Defeito 2 | BUG010: o consolidador de métricas (`atualizar_documentos.py`) lia mal o log dos testes e publicava 1/58 casos aprovados e requisitos 0/39 |
| Correção 2 | Leitor corrigido e métricas regeneradas; teste de regressão CT059 (`LeitorDeResultadosTest`) |
| Versão e tag | 1.3.1, tag `v1.3.1-A3` |
| Commit | <<PREENCHER: hash curto do commit final de conteúdo>> |
| Data da correção | <<PREENCHER: data do commit>> |
| Efeito sobre o aceite | Nenhum cálculo do cliente mudou: Padrão, Comissionado e Por Produção seguem as fórmulas do T1. A mudança só passa a aceitar percentuais acima de 100%; as métricas passam a refletir a execução real |
