# Testes de Aceitação

Entregável 6.5: cenário testado, resultado esperado, resultado obtido e situação final.
Os cenários são os critérios de aceitação do cliente (T1, seção 9). Os resultados referem-se à última execução da suíte automatizada: <!--A:testes-->80<!--/A--> testes, <!--A:resultado-->OK, nenhum teste falhou<!--/A-->, em <!--A:data-->30/11/2026 21:12<!--/A--> (`04_Testes/evidencias/saida_unittest.md`), executor <!--A:executor-->Yuri Soares Dutra<!--/A-->. Se a suíte falhar, a situação das linhas abaixo deixa de valer.

| ID | Cenário | Esperado | Obtido (valores verificados pelas asserções) | Situação | Casos |
|---|---|---|---|---|---|
| AC01 | Cadastrar os três tipos de colaborador | Padrão, Comissionado e Por Produção cadastrados, com matrícula gerada | Três colaboradores gravados com os dados de cada tipo; matrículas sequenciais e únicas; senha inicial = data de nascimento | Aprovado | CT001, CT002, CT003, CT008 |
| AC02 | Validar dados obrigatórios e valores inválidos | Recusar nome vazio, valores negativos e texto no lugar de número, sem gravar | Nome vazio, salário -5, percentual -1, valor por unidade -1, "abc" e "1.5000" recusados (HTTP 400 ou erro de validação); nenhum registro criado | Aprovado | CT004–CT007, CT042, CT046, CT047 |
| AC03 | Calcular corretamente cada categoria | Exemplos do T1 | Padrão 3.000,00 → 3.000,00; Comissionado (base 3.000,00, vendas 5.000,00, 3%) → 3.150,00; vendas 4.999,99 → 3.150,00; Produção (base 1.000,00, 2,50/un) 99 un → 1.247,50 e 200 un → 1.500,00, sem bônus | Aprovado | CT015–CT019 |
| AC04 | Gerar folha individual e consolidada | Folha do mês e recibo com os campos exigidos | Folha de março/2026 com os 5 colaboradores da massa; recibo mostra matrícula, nome, tipo, salário base, vendas, adicional e líquido, com aviso PRÉVIA só em mês aberto | Aprovado | CT020, CT029-A, CT029-M |
| AC05 | Exibir o total geral da folha | Total = soma dos salários finais | Total geral 16.900,00; por categoria: Comissionado 3.150,00 e Produção 2.250,00; 5 colaboradores | Aprovado | CT021 |
| AC06 | Permitir novos tipos de remuneração | Novo calculador sem alterar os existentes | Tipo EXPERIMENTAL (adicional fixo de 100,00) → 1.100,00; os 3 tipos existentes mantêm os resultados | Aprovado | CT031 |
## C. Casos manuais

Casos que dependem de uma pessoa. O resultado de cada um está na tabela abaixo, e o script de métricas lê as linhas que começam com `MM`. A rodada preliminar de 11/11/2026 (capturas `01_` a `24_` em `04_Testes/evidencias/Prints/`, feita com o atalho antigo, que não faz parte da rodada B) foi **substituída pela rodada B de 24/11/2026**, executada com `python run.py` e registrada nas capturas `MM01B_NN_...` e `MM02B_NN_...` da mesma pasta. O passo a passo de cada captura está em `04_Testes/evidencias/Sequencia_das_Evidencias_MM01B_MM02B.md`. Os testes manuais foram feitos por integrantes da equipe, conforme resposta do professor de 23/11/2026 (`09_Homologacao/evidencias/resposta_professor_23-11-2026.jpeg`).

| Código | Caso | Descrição | Critério | Resultado | Situação | Data | Responsável |
|---|---|---|---|---|---|---|---|
| MM01 | CT037-M | Iniciar com `python run.py`, trocar a senha, cadastrar um colaborador, fechar e reabrir | Login `1 / 01012000` e troca obrigatória funcionam; o colaborador cadastrado continua na lista depois de reabrir | Login e troca de senha do Administrador conferidos (MM01B_03 a 06). Cadastro de Pedro Kolling, matrícula 2 (MM01B_07 e 08). Servidor reiniciado, com log novo (MM01B_12). Lista reaberta com Administrador e Pedro Kolling (MM01B_13). Ressalvas na nota abaixo da tabela | Aprovado | 24/11/2026 | Pedro Kolling |
| MM02 | CT039 | Roteiro de usabilidade com 2 participantes (P1 RH, P2 Financeiro) | Todas as tarefas aplicáveis ao perfil concluídas sem ajuda, dentro dos limites de tempo e de erros do Plano, e nota média ≥ 4 | P1 (RH, matrícula 2): T1 a T5, 5 de 5 aplicáveis, chegaram ao resultado esperado nas capturas MM02B_01 a 17. P2 (Financeiro, matrícula 4): 3 de 3 aplicáveis (T1, T4 e T5), capturas MM02B_20 a 31. Todas feitas sem ajuda; tempos de 1 min por tarefa, exceto o T3 do P1, com 3 min; notas 5 e 5 (média 5,0); erros por tarefa: 0 | Aprovado | 24/11/2026 | João Vitor Fraga da Rocha |

### Registro do roteiro de usabilidade (MM02 / CT039)

Rodada B, aplicada em 24/11/2026 por integrantes da equipe. Medidas esperadas conforme `Plano_de_Testes.md`, seção "Roteiro de Usabilidade". Perfil Financeiro: T2 e T3 não se aplicam, porque cadastro, geração da folha e lançamentos exigem nível 1 (`colaboradores.py:119`, `folha.py:140, 199, 243`).

| Participante | Nome | Perfil | Conta usada (matrícula) |
|---|---|---|---|
| P1 | Yuri (usou a conta de Pedro Kolling) | RH (nível 1) | 2 (Pedro Kolling) |
| P2 | Pedro (usou a conta de Yuri) | Financeiro (nível 2) | 4 (Yuri) |
| Facilitador | João Vitor Fraga da Rocha | QA | não se aplica |

| Participante | Perfil | Conta usada (matrícula) | Tarefa | Medida esperada | Sem ajuda? | Tempo | Erros | Capturas |
|---|---|---|---|---|---|---|---|---|
| P1 | RH | 2 | T1. Entrar e trocar a própria senha | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_01 a 03 |
| P1 | RH | 2 | T2. Cadastrar colaborador Comissionado | ≤ 3 min; ≤ 2 erros | Sim | 1 min | 0 | MM02B_04 e 05 |
| P1 | RH | 2 | T3. Gerar a folha, lançar vendas e consultar o resumo | ≤ 5 min; ≤ 2 erros | Sim | 3 min | 0 | MM02B_06 a 10 |
| P1 | RH | 2 | T4. Filtrar a folha por tipo e salário máximo | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_11 a 14 |
| P1 | RH | 2 | T5. Abrir e imprimir o próprio recibo de mês fechado | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_15 a 17; o fechamento do mês não foi capturado |
| P2 | Financeiro | 4 | T1. Entrar e trocar a própria senha | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_20 a 23 |
| P2 | Financeiro | 4 | T2. Cadastrar colaborador Comissionado | não se aplica ao perfil Financeiro | não se aplica | não se aplica | não se aplica | menu sem "Novo colaborador" em MM02B_22 |
| P2 | Financeiro | 4 | T3. Gerar a folha, lançar vendas e consultar o resumo | não se aplica ao perfil Financeiro | não se aplica | não se aplica | não se aplica | menu sem lançamentos |
| P2 | Financeiro | 4 | T4. Filtrar a folha por tipo e salário máximo | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_24 a 27 |
| P2 | Financeiro | 4 | T5. Abrir e imprimir o próprio recibo de mês fechado | ≤ 2 min; ≤ 1 erro | Sim | 1 min | 0 | MM02B_29 a 31 (recibo de Dezembro/2026; a preparação está em MM02B_28) |

**Perfil Colaborador (nível 3)**: T1 e T5 com uma conta nível 3. Verificação do Plano, fora do critério dos 2 participantes. A rodada B não repetiu este perfil; a evidência vem da **rodada preliminar de 11/11/2026** (capturas `12_` a `22_` em `04_Testes/evidencias/Prints/`, descritas em `Sequencia_das_Evidencias_MM01_MM02.md`), na qual a conta de matrícula 2 (Pedro Kolling) tinha nível 3 (menu "Pedro Kolling (Comum)"). As capturas `MM02B_15` a `17` mostram a conta de RH (matrícula 2 da rodada B) e **não** são evidência do nível 3.

| Perfil | Conta usada | Tarefa | Resultado | Capturas |
|---|---|---|---|---|
| Colaborador | Matrícula 2, Pedro Kolling, nível 3 (rodada preliminar de 11/11/2026) | T1. Entrar e trocar a própria senha | Captura 12: aviso "Por segurança, troque a senha inicial antes de continuar". Captura 13: "Minhas folhas" vazia. Tempo e erros: não registrados na rodada preliminar | `12_MM02_colaborador_troca_senha_inicial`, `13_MM02_colaborador_minhas_folhas_vazio` |
| Colaborador | Matrícula 2, Pedro Kolling, nível 3 (rodada preliminar de 11/11/2026) | T5. Abrir e imprimir o próprio recibo de mês fechado | Recibo na tela e visualização de impressão exibidos. Tempo e erros: não registrados na rodada preliminar | `21_MM02_T5_recibo_na_tela_Pedro_Kolling`, `22_MM02_T5_impressao_recibo_21h55` |

**Resumo por participante**

| Participante | Tarefas aplicáveis concluídas sem ajuda | Nota "foi fácil de usar" (1 a 5) |
|---|---|---|
| P1 (RH) | 5 de 5 aplicáveis | 5 |
| P2 (Financeiro) | 3 de 3 aplicáveis | 5 |
| Média | | 5,0 |

Critério de aprovação: todas as tarefas aplicáveis ao perfil de cada participante (RH: T1 a T5; Financeiro: T1, T4 e T5) concluídas sem ajuda, dentro dos limites de tempo e de erros do Plano, e nota média ≥ 4. Resultado: Aprovado.

### Reexecução do CT037-M no pacote final (regressão, versão 1.3.1)

A rodada B (MM01) foi feita em 24/11/2026 com o ZIP da branch `develop` da versão 1.3, antes da correção do BUG009 (comissão sem teto de 100%). Esta reexecução repete o CT037-M com o **ZIP executável final** (`07_Executavel/`), em pasta vazia, e confere o caso do BUG009 na tela. Não substitui o MM01: complementa, para que a versão entregue seja a versão testada. Passo a passo em `04_Testes/evidencias/Sequencia_das_Evidencias_MM01C.md`.

| Campo | Valor |
|---|---|
| Versão e pacote testados | Versão 1.3.1; `Projeto_FolhaPagamento_Executavel.zip` de `07_Executavel/`, 65065 bytes, SHA-256 `CC2B82D1DA7FEA770394AA9DE06D22ADAC821DB6E91E4C9F8DE02C6FC61899A4` |
| Data e hora | 02/12/2026, de 19:22 a 19:31 (versões e SHA-256 conferidos antes, às 18:20 a 18:23) |
| Executor | João Vitor Fraga |
| Ambiente | Windows 11 Home 25H2 (compilação 26200.9974), Python 3.13.3, Flask 3.1.3 e Google Chrome 158.0.8127.108 (64 bits) |
| Pasta usada | `C:\Teste_MMC\Projeto_FolhaPagamento_Executavel\Projeto_FolhaPagamento\05_Codigo_Fonte` |
| Resultado do CT037-M (iniciar, trocar a senha, cadastrar, fechar, reabrir, colaborador continua na lista) | **Aprovado**. Pasta recém-extraída e `python run.py` (MM01C_01 e 03), login e troca de senha do Administrador (MM01C_04 a 07), cadastro de Pedro Kolling, matrícula 2 (MM01C_08 e 09), servidor reiniciado com log novo (MM01C_11), login com a senha nova (MM01C_12) e lista reaberta com Administrador e Pedro Kolling (MM01C_13). Lacunas: MM01C_02 (`pip install`) e MM01C_10 (Ctrl+C) não foram capturadas, e a mensagem de aviso da troca não aparece em MM01C_06 |
| Conferência do BUG009 (Comissionado, base 1.000,00, comissão 150,00; vendas 2.000,00 → adicional 3.000,00 e total 4.000,00) | Cadastro aceito sem erro, com comissão 150,00% na lista (MM01C_14 e 15). Com vendas 2.000,00, a folha de Dezembro/2026 mostra Adicionais R$ 3.000,00 e Total R$ 4.000,00 (MM01C_16 e 17) |
