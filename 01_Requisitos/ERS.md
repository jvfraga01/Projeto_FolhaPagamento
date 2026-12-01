# 2. Especificação de Requisitos de Software (ERS)

## Introdução
 Objetivo:  especificar os requisitos do Sistema de Folha de Pagamento.
 Escopo:  conforme o Documento de Visão.
 Fontes:  Requisitos do Cliente (RF001–RF009, RN001–RN008, RNF001–RNF004), sistema anterior e decisões do responsável pelo projeto (RF010 em diante). Os desvios em relação ao cliente estão listados abaixo e controlados em `01_Requisitos/Registro_de_Aceite_de_Desvios.md`.

 Definições e siglas 
| Termo | Significado |
|---|---|
| RF / RN / RNF | Requisito funcional / Regra de negócio / Requisito não funcional |
| Período | Mês/ano de uma folha (ABERTO ou FECHADO) |
| Meta | Valor mínimo de vendas (R$) ou produção (un) do mês para ter direito ao adicional |
| Adicional | Comissão (comissionado) ou produtividade (produção) somada ao salário base |
| Nível 1/2/3 | Perfis Administrador-RH / Financeiro / Colaborador |
| Exclusão lógica | Mudar o status para Inativo, sem apagar o registro |

## Requisitos Funcionais
| ID | Descrição | Origem |
|---|---|---|
| RF001 | Cadastrar colaborador com matrícula (gerada pelo sistema), nome, salário base, tipo, data de nascimento e datas de contrato. | Cliente |
| RF002 | Cadastrar colaborador  Padrão  (recebe apenas o salário base). | Cliente |
| RF003 | Cadastrar colaborador  Comissionado  informando o percentual de comissão; as vendas são lançadas por mês (RF015). | Cliente |
| RF004 | Cadastrar colaborador  por Produção  informando o valor por unidade; a quantidade é lançada por mês (RF015). | Cliente |
| RF005 | Consultar a lista de colaboradores com dados cadastrais e remuneratórios. | Cliente |
| RF006 | Calcular automaticamente o salário final conforme o tipo de remuneração, usando exatamente as fórmulas do cliente (RN008). | Cliente |
| RF007 | Gerar a folha (matrícula, nome, tipo, salário final) de todos os colaboradores do mês. | Cliente |
| RF008 | Emitir o resumo da folha: custo total, quantidade de colaboradores e total por categoria. | Cliente |
| RF009 | Manter cadastros: incluir, alterar, consultar e remover (a remoção é  lógica , ver RF013). | Cliente |
| RF010 | Autenticar por matrícula e senha; encerrar sessão (logout). Existe um administrador inicial criado com o banco. | Responsável |
| RF011 | Permitir que o usuário altere a própria senha. O RH pode redefinir a senha de outro usuário para a senha inicial. | Responsável |
| RF012 | Controlar o acesso por nível (1, 2 e 3)  no backend , inclusive por URL direta. | Responsável |
| RF013 | Desabilitar e reativar colaborador, preservando todo o histórico. | Responsável |
| RF014 | Gerar a folha de um mês (período), incluindo quem tinha contrato no mês, mesmo que hoje esteja desabilitado. | Responsável |
| RF015 | Lançar as vendas (R$) e a produção (un) do mês e recalcular a folha aberta. | Responsável |
| RF016 | Fechar o mês, congelando os valores calculados (sem reabertura). | Responsável |
| RF017 | Consultar as próprias folhas (meses fechados) e emitir/imprimir o recibo individual. | Responsável |
| RF018 | Filtrar colaboradores (nome, salário máximo, tipo, status) e folha (nome, salário máximo, tipo), de forma combinada. | Responsável |
| RF019 | **(Opcional, desativado por padrão)** Calcular metas mensais progressivas (RN009 a RN011), somente quando o modo com metas for ativado (`REGIME_METAS=1`) e aceito pelo cliente. | Responsável |
| RF020 | Imprimir o relatório consolidado e o recibo. | Cliente (relatórios) |
| RF021 | Exigir a troca da senha inicial (data de nascimento, DDMMAAAA) no primeiro login: enquanto não trocar, só a troca de senha e o logout funcionam; a nova senha não pode ser a inicial; a tela de login não exibe credenciais. | Responsável |

## Regras de Negócio
| ID | Descrição | Origem |
|---|---|---|
| RN001 | Toda matrícula é única (gerada automaticamente pelo sistema). | Cliente |
| RN002 | O nome do colaborador é obrigatório. | Cliente |
| RN003 | O salário base não pode ser negativo. | Cliente |
| RN004 | O valor de vendas não pode ser negativo. | Cliente |
| RN005 | O percentual de comissão não pode ser negativo (não há limite máximo, conforme o T1). | Cliente |
| RN006 | A quantidade produzida não pode ser negativa. | Cliente |
| RN007 | O valor por unidade produzida não pode ser negativo. | Cliente |
| RN008 | O salário final é calculado automaticamente pelo sistema, **sem meta, progressão, bônus ou teto**: Padrão = salário base; Comissionado = salário base + (vendas × percentual de comissão); Por Produção = salário base + (quantidade produzida × valor por unidade). | Cliente |
| RN009 | **[Opcional – modo com metas]** Se a meta do mês não for atingida, o adicional é R$ 0,00 (o salário base é mantido). | Responsável |
| RN010 | **[Opcional – modo com metas]** Meta atingida: comissão = vendas × percentual; o percentual sobe 1 ponto a cada R$ 2.000,00 vendidos acima da meta, até o teto de 10%. Produção: unidades × valor da unidade, com bônus de 1% a cada 50 un acima da meta, até 10%. | Responsável / equipe |
| RN011 | **[Opcional – modo com metas]** Meta mínima de vendas R$ 5.000,00 (produção: 100 un). A meta do mês seguinte sobe um passo (R$ 2.000,00 / 50 un) se a anterior foi batida; senão repete. Meta de folha já gerada não muda. | Responsável / equipe |
| RN012 | Folha de mês fechado é imutável (inclusive no banco) e não pode ser reaberta. | Responsável |
| RN013 | Existe uma única folha por colaborador por mês. | Responsável |
| RN014 | Entram na folha do mês os colaboradores com contrato vigente naquele mês. | Responsável |
| RN015 | O nível 3 só acessa as próprias folhas e somente de meses fechados. | Responsável |
| RN016 | Colaboradores nunca são excluídos fisicamente. | Responsável |
| RN017 | Senhas são guardadas com hash; a senha inicial é a data de nascimento em DDMMAAAA e deve ser trocada no primeiro login (RF021). | Responsável |
| RN018 | Não há descontos: salário final = salário base + adicionais. | Responsável |

## Requisitos Não Funcionais
| ID | Descrição | Origem |
|---|---|---|
| RNF001 | Interface amigável e intuitiva (menu por perfil, tema claro/escuro). | Cliente |
| RNF002 | Validar os dados de entrada antes de qualquer cálculo. | Cliente |
| RNF003 | Armazenar os registros de forma persistente (SQLite). | Cliente |
| RNF004 | Permitir novos tipos de remuneração sem alterar os cálculos existentes (calculadores registrados em `CALCULADORES`). | Cliente |
| RNF005 | Segurança: hash de senha, proteção CSRF, escape de saída (XSS), cabeçalho CSP, cookie HttpOnly/SameSite, SQL parametrizado. | Responsável |
| RNF006 | Instalação e uso simples: iniciar com dois cliques; banco e administrador criados automaticamente. | Responsável |
| RNF007 | Precisão monetária: valores em centavos inteiros, arredondamento meio-para-cima. | Equipe |
| RNF008 | Testabilidade: regras de negócio isoladas em módulo puro; cobertura de testes ≥ 80%. | PGQ |
| RNF009 | Portabilidade: executa em Windows com Python 3.10+ (Linux e macOS não são verificados nesta entrega). | Equipe |

## Desvios em relação ao documento do cliente (para validação)
Situação possível: **Resolvido** (comportamento do cliente preservado), **Pendente de aceite** (implementado, mas sem registro de aprovação), **Aceito**(aprovação registrada). O registro de aprovação de cada item fica em `01_Requisitos/Registro_de_Aceite_de_Desvios.md`.

| ID | Desvio | Tratamento adotado | Situação |
|---|---|---|---|
| D1 | Metas, progressão, bônus e teto de comissão (RN009–RN011) alteram as fórmulas do cliente. | O cálculo **padrão** segue exatamente as fórmulas do cliente (RN008). O regime de metas virou modalidade **opcional**, desligada por padrão (`REGIME_METAS=1` para ligar) e só deve ser usada após aceite. | **Resolvido** (padrão = cliente); regime opcional Aceito em 30/10/2026 |
| D2 | Vendas e produção lançadas por mês (RF015) em vez de informadas só no cadastro (RF003/RF004). | Cadastro guarda percentual e valor por unidade; o total do mês é lançado na folha. | Aceito em 29/10/2026 |
| D3 | Remoção lógica no lugar de exclusão física (RF009 → RF013, RN016). | Colaborador fica Inativo; histórico preservado; some da lista padrão e da folha de meses sem contrato. | Aceito em 29/10/2026 |
| D4 | Folha mensal apenas de quem tem contrato no mês (RF007 → RN014). | Filtro por datas de contrato. | Aceito em 29/10/2026 |
| D5 | Matrícula gerada automaticamente (RF001, RN001). O cliente exige matrícula no cadastro, sem definir o mecanismo. | Sequencial gerada pelo banco (`AUTOINCREMENT`). | Aceito em 29/10/2026 |
| D6 | Funções extras: login, perfis, competência mensal, fechamento, recibo (RF010–RF012, RF014, RF016–RF018). | Ampliação de escopo; não altera as fórmulas do cliente. | Aceito em 30/10/2026 |


## Critérios de Aceitação
| Requisito | Critério |
|---|---|
| RF001–RF004 | Cadastrar os três tipos; matrícula gerada e exibida na lista; campos obrigatórios validados. |
| RF005, RF018 | Lista exibe nome, tipo, salário e status; filtros combinados retornam somente o esperado. |
| RF006, RN008 | Padrão: 3.000,00 → 3.000,00. Comissionado (3%), base 3.000,00: vendas 5.000,00 → total 3.150,00; vendas 4.999,99 → adicional 150,00 (arredondado) e total 3.150,00; percentual cadastrado de 15% é aplicado sem teto; comissão de 150% (base 1.000,00, vendas 2.000,00) → adicional 3.000,00 e total 4.000,00 (CT058). Produção, base 1.000,00 e valor 2,50: 99 un → adicional 247,50 e total 1.247,50; 100 un → 250,00; 200 un → 500,00 (sem bônus). |
| RF019 (opcional) | Só com `REGIME_METAS=1`: vendas abaixo da meta → adicional 0,00; percentual sobe 1 ponto a cada R$ 2.000,00 acima da meta e nunca passa de 10%; produção abaixo de 100 un → 0,00. Validado pelo cliente somente após o aceite de D1. |
| RF007, RF014 | Folha do mês lista todos com contrato vigente e o total confere com a soma dos salários finais. |
| RF008, RF020 | Resumo mostra total, quantidade e total por categoria; relatório pode ser impresso. |
| RF009, RF013 | Alterar atualiza o cadastro sem afetar meses fechados; desabilitar impede login e mantém o histórico; reativar devolve o acesso. |
| RF010, RF011 | Login com credenciais válidas entra; inválidas são recusadas; troca de senha exige a senha atual. |
| RF021 | Login com a senha inicial leva à troca de senha e bloqueia as demais páginas; a nova senha não pode ser a inicial; a tela de login não mostra credenciais (CT052, CT053). |
| RF012, RN015 | Nível 3 recebe 403 (sem dados) ao acessar a folha de outro ou áreas de gestão; Financeiro não altera nada. |
| RF015, RF016, RN012 | Lançamentos recalculam a folha aberta; após fechar, qualquer alteração é recusada (aplicação e banco). |
| RN001–RN007 | Valores inválidos ou negativos são recusados com mensagem. |
| RNF001 | Roteiro de usabilidade (CT039): todas as tarefas aplicáveis ao perfil de cada participante concluídas sem ajuda, dentro dos limites de tempo e de erros de cada tarefa do Plano de Testes, e nota média ≥ 4 (escala 1 a 5) em "foi fácil de usar". |
| RNF002 | Dado inválido (nome vazio, valor negativo, texto no lugar de número) é recusado antes de qualquer cálculo ou gravação (CT042). |
| RNF003 | Dados cadastrados continuam disponíveis após encerrar e reabrir o sistema (CT040). |
| RNF004 | Um novo calculador pode ser incluído sem modificar os existentes: adicional fixo de R$ 100,00 sobre base de R$ 1.000,00 resulta em R$ 1.100,00 e os 3 tipos existentes mantêm os resultados (CT031). |
| RNF007 | 1.000,50 × 3% = 30,02 (meio para cima); valores guardados em centavos inteiros (CT041). |

## Matriz de Rastreabilidade
Casos de uso (UC) em `02_Analise/Casos_de_Uso.md`; casos de teste (CT) em `04_Testes/Casos_de_Teste.md`.
**Status técnico:** Implementado = existe no sistema. **Aceite do cliente:** Validado / Aceito (ver `Registro_de_Aceite_de_Desvios.md`). Requisitos "Cliente" sem desvio dependem apenas da homologação final (A3).

| Requisito             | Caso de Uso   | Classe / Módulo                   | Caso de Teste                 | Status        | Aceite do cliente |
|---|---|---|---|---|---|
| RF001, RF002          | UC001         | Colaborador (`colaboradores.py`)  | CT001, CT004, CT005, CT008, CT038 | Implementado | Matrícula automática: Aceito (D5) em 29/10/2026 |
| RF003                 | UC001         | Colaborador, CalculoComissionado  | CT002, CT058                  | Implementado  | Lançamento mensal: Aceito (D2) em 29/10/2026 |
| RF004                 | UC001         | Colaborador, CalculoProducao      | CT003                         | Implementado  | Lançamento mensal: Aceito (D2) em 29/10/2026 |
| RF005, RF018          | UC002         | Colaborador (lista/filtros)       | CT009, CT010, CT011           | Implementado  | Homologação A3 |
| RF006, RN008          | UC003         | `regras.py` (calculadores)        | CT015–CT019, CT058            | Implementado  | Fórmulas = cliente; homologação A3 |
| RF019, RN009–RN011    | UC003         | `regras.py` (modo com metas)      | CT035, CT045, CT054, CT055                  | Implementado (opcional) | Aceito (D1) em 30/10/2026 |
| RF007, RF014, RN014   | UC003         | Folha, Periodo (`folha.py`)       | CT020, CT034                  | Implementado  | Aceito (D4) em 29/10/2026 |
| RF008, RF020          | UC004         | Folha (relatório)                 | CT021, CT030                  | Implementado  | Homologação A3 |
| RF009, RN016          | UC005         | Colaborador                       | CT012, CT050                         | Implementado  | Exclusão lógica: Aceito (D3) em 29/10/2026 |
| RF013                 | UC006         | Colaborador                       | CT013, CT014, CT036           | Implementado  | Aceito (D3) em 29/10/2026 |
| RF010                 | UC008         | Autenticação (`auth.py`)          | CT022, CT037-A                  | Implementado  | Aceito (D6) em 30/10/2026 |
| RF011                 | UC007, UC009  | Autenticação                      | CT023, CT049                         | Implementado  | Aceito (D6) em 30/10/2026 |
| RF021                 | UC008, UC009  | Autenticação (`auth.py`, `__init__.py`) | CT052, CT053, CT037-A | Implementado  | — (decisão da equipe, BUG002) |
| RF012, RN015          | UC008         | Autorização (`@nivel_exigido`)    | CT024, CT025, CT026           | Implementado  | Aceito (D6) em 30/10/2026 |
| RF015                 | UC010         | Folha (lançamentos)               | CT006, CT007, CT020, CT051           | Implementado  | Aceito (D2) em 29/10/2026 |
| RF016, RN012, RN013   | UC011         | Periodo, Folha                    | CT027, CT028, CT048                  | Implementado  | Aceito (D6) em 30/10/2026 |
| RF017                 | UC012         | Folha (recibo)                    | CT029-A, CT029-M              | Implementado  | Aceito (D6) em 30/10/2026 |
| RN001                 | UC001         | Banco (`AUTOINCREMENT`)           | CT008                         | Implementado  | Aceito (D5) em 29/10/2026 |
| RN002–RN007           | UC001, UC010  | Validação (`regras.py`)           | CT004–CT007, CT038, CT058     | Implementado  | Homologação A3 |
| RN017, RN018          | UC008, UC003  | `auth.py`, `regras.py`            | CT001, CT015, CT022           | Implementado  | Aceito (D6) em 30/10/2026 |
| RNF001                | UC001–UC012   | Interface (`templates/`)          | CT039                         | Implementado; resultado na seção final | Homologação A3 |
| RNF002                | UC001, UC010  | Validação (`regras.py`, rotas)    | CT042, CT004–CT007, CT046, CT047            | Implementado  | Homologação A3 |
| RNF003                | todos         | `db.py`, `schema.sql` (SQLite)    | CT040                         | Implementado  | Homologação A3 |
| RNF004                | —             | `CALCULADORES`                    | CT031                         | Implementado  | Homologação A3 |
| RNF005                | UC008         | Segurança (`__init__.py`)         | CT024, CT025, CT032, CT033    | Implementado  | — (requisito da equipe) |
| RNF006                | UC008         | `run.py`, `db.py` | CT037-A, CT037-M | Implementado; resultado na seção final | — (requisito da equipe) |
| RNF007                | UC003         | `regras.py` (centavos)            | CT041, CT016, CT019           | Implementado  | — (requisito da equipe) |
| RNF008                | —             | `regras.py` isolado; `coverage.py`; `atualizar_documentos.py` | CT043, CT059   | Implementado; cobertura <!--A:cobertura-->92%<!--/A--> (`04_Testes/evidencias/`) | — (requisito do PGQ) |
| RNF009                | —             | Python 3.10+ / Flask              | CT044                         | Verificado no Windows (`04_Testes/evidencias/`)  | — (requisito da equipe) |

## Resultado dos testes por requisito
Gerado por `05_Codigo_Fonte/atualizar_documentos.py` a partir de `04_Testes/Casos_de_Teste.md`, `09_Homologacao/Testes_de_Aceitacao.md` e das evidências em `04_Testes/evidencias/`. Complementa a matriz de rastreabilidade acima com o resultado obtido e o status final de cada requisito.

<!--AUTO:resultado_requisitos-->
| Requisito | Casos de teste | Resultado obtido | Status final |
|---|---|---|---|
| RF001 | CT001, CT047 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF002 | CT001 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF003 | CT002, CT058 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF004 | CT003 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF005 | CT009 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF006 | CT015, CT016, CT017, CT018, CT019, CT058 | 6 de 6 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF007 | CT020 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF008 | CT021 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF009 | CT012, CT050 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF010 | CT022, CT037-A, CT037-M, CT052 | 4 de 4 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF011 | CT023, CT049, CT052 | 3 de 3 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF012 | CT024, CT026 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF013 | CT013, CT014, CT036, CT056 | 4 de 4 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF014 | CT020, CT056, CT057 | 3 de 3 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF015 | CT020, CT051 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF016 | CT027 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF017 | CT029-A, CT029-M | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF018 | CT010, CT011 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF019 | CT054, CT055 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF020 | CT030 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RF021 | CT052 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN001 | CT008 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN002 | CT004 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN003 | CT005, CT038, CT046 | 3 de 3 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN004 | CT006 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN005 | CT006, CT058 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN006 | CT007 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN007 | CT007 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN008 | CT015, CT016, CT017, CT018, CT019 | 5 de 5 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN009 | CT045 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN010 | CT054 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN011 | CT035, CT055 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN012 | CT027, CT048 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN013 | CT028, CT048 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN014 | CT034, CT057 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN015 | CT025 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN016 | CT050, CT056 | 2 de 2 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN017 | CT049 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
| RN018 | CT015 | 1 de 1 caso(s) aprovado(s) (30/11/2026 21:12) | Atendido |
<!--/AUTO-->
