# Sequência das Evidências Manuais, rodada C: reexecução do MM01 (CT037-M) no pacote final

Esta rodada repete o CT037-M com o **ZIP executável final** de `07_Executavel/` (versão 1.3.1, com a correção do BUG009), em pasta vazia, e confere na tela o caso da comissão de 150%. Ela complementa a rodada B (`Sequencia_das_Evidencias_MM01B_MM02B.md`), que usou a versão 1.3. Tudo o que for escrito como "visto" tem de ter sido lido na própria imagem; o que não aparecer nas capturas fica como **Lacuna**.

As capturas ficam em `04_Testes/evidencias/Prints/` com o nome `MM01C_NN_<descrição>_HHhMM.png` (NN = posição na sequência).

## 1. Identificação da rodada

| Campo | Valor |
|---|---|
| Data e hora | <<Início dia 02/12/2026 às 19:22 / Fim dia 02/12/2026 às 19:31>> |
| Executor | <<João Vitor Fraga>> |
| Sistema operacional | <<Windows 11>> |
| Navegador | <<Google Chrome, versão 159.0.8154.33>> |
| Python e Flask | <<Python 3.12.10 e Flask 3.1.3>> |
| Pacote testado | <<07_Executavel 58,7 KB (60.131 bytes) / SHA-256: DD246100AB7BC8DBA3C984EDAA3F86B16A0702FF4CBE0434E8504A3DC4A49954>> |
| Pasta usada | <<C:\Teste_MMC>> |
| Resultado do CT037-M | <<Aprovado>> |

## 2. CT037-M: iniciar, trocar a senha, cadastrar, fechar e reabrir

Conta: Administrador, matrícula 1 (`1 / 01012000`).

| Passo | Capturas | O que se vê | Prova |
|---|---|---|---|
| Pasta vazia, ZIP descompactado | <<MM01C_01>> | <<Explorer em 05_Codigo_Fonte, 12 itens (app, tests, run.py etc.), sem pasta instance>> | <<Primeira abertura sem pasta instance>> |
| `pip install -r requirements.txt` e `python run.py` | <<MM01C_02, MM01C_03>> | <<Menu "Abrir com > Python" sobre run.py; console py.exe com "Sistema rodando em http://127.0.0.1:5000" e "Running on http://127.0.0.1:5000">> | <<Sistema iniciado pelo run.py no Windows>> |
| Tela de login e entrada com `1 / 01012000` | <<MM01C_04, MM01C_05>> | <<Tela "Acesso ao Sistema" em 127.0.0.1:5000/login, com Matrícula e Senha vazios; depois matrícula 1 e senha oculta>> | <<Login exibido na primeira abertura e credencial inicial digitada>> |
| Troca obrigatória da senha | <<MM01C_06, MM01C_07>> | <<"Alterar minha senha" (/senha), logado como "Administrador (Admin/RH)"; campos vazios e depois preenchidos (senha oculta)>> | <<Troca de senha no primeiro acesso>> |
| Cadastrar um colaborador | <<MM01C_08>> | <<Mensagem "Senha alterada com sucesso." em /colaboradores; só a matrícula 1, Administrador, Ativo>> | <<Senha trocada e usuário padrão criado>> |
| Fechar o console (Ctrl+C) | <<MM01C_09, MM01C_10>> | <<Formulário "Novo colaborador" (Pedro Kolling, 01/01/2005, salário 2000, Padrão); depois "Colaborador cadastrado. Matrícula 2…" e a linha de Pedro Kolling com R$ 2.000,00>> | <<Cadastro gravado no banco>> |
| Abrir de novo com `python run.py` | <<MM01C_11>> | <<Log do console com GET /login, POST /login 401 (19:25:31) e depois 302, POST /senha 302 e POST /colaboradores/novo 302>> | <<Sequência real das requisições; a tentativa 401 e o login seguinte aparecem>> |
| Mesmo cadastro depois de reabrir | <<MM01C_12, MM01C_13>> | <<Console reiniciado às 19:28:07 e Explorer com 13 itens; depois a lista com Administrador e Pedro Kolling (R$ 2.000,00)>> | <<Dados continuam depois de fechar e reabrir>> |

## 3. Conferência do BUG009 (comissão acima de 100%) na tela

Cadastro de um Comissionado com salário base 1.000,00 e comissão base 150,00; geração da folha do mês; lançamento de vendas 2.000,00.

| Passo | Capturas | O que se vê | Esperado |
|---|---|---|---|
| Cadastro aceito com comissão 150,00 | <<MM01C_14, MM01C_15>> | <<Formulário com "Teste comissao 150", Comissionado, salário 1000 e comissão base 150%. Depois a mensagem "Colaborador cadastrado. Matrícula 3…" e a linha 3 com R$ 1.000,00 e 150,00%. Cadastro aceito.>> | Colaborador cadastrado, sem mensagem de erro de percentual |
| Lançamento de vendas 2.000,00 e folha recalculada | <<MM01C_16, MM01C_17>> | <<Lançamento de vendas 2000 para a matrícula 3. Depois "Lançamentos salvos e folha recalculada.": salário R$ 1.000,00, adicionais R$ 3.000,00, total R$ 4.000,00 e total exibido R$ 6.000,00.>> | Adicional R$ 3.000,00 e total R$ 4.000,00 |

## 4. Lacunas

<<python --version e pip show flask (registrados no terminal fora das capturas); a mensagem de erro do primeiro login (POST /login 401 às 19:25:31, visível só no log); a pasta instance aberta (aparece apenas como "13 itens"). Também ficou fora o servidor aberto às 19:22 antes do teste.>>
