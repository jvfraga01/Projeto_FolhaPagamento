# Sequência das Evidências Manuais, rodada C: reexecução do MM01 (CT037-M) no pacote final

Esta rodada repete o CT037-M com o **ZIP executável final** de `07_Executavel/` (versão 1.3.1, com a correção do BUG009), em pasta vazia, e confere na tela o caso da comissão de 150%. Ela complementa a rodada B (`Sequencia_das_Evidencias_MM01B_MM02B.md`), que usou a versão 1.3. Tudo o que for escrito como "visto" tem de ter sido lido na própria imagem; o que não aparecer nas capturas fica como **Lacuna**.

As capturas ficam em `04_Testes/evidencias/Prints/` com o nome `MM01C_NN_<descrição>_HHhMM.png` (NN = posição na sequência).

## 1. Identificação da rodada

| Campo | Valor |
|---|---|
| Data e hora | <<PREENCHER: data e hora de início e de fim, lidas no relógio do Windows e nas capturas>> |
| Executor | <<PREENCHER: nome de quem executou>> |
| Sistema operacional | <<PREENCHER: versão do Windows>> |
| Navegador | <<PREENCHER: navegador e versão>> |
| Python e Flask | <<PREENCHER: saída de `python --version` e `pip show flask`>> |
| Pacote testado | <<PREENCHER: nome e tamanho do ZIP de `07_Executavel/` e o SHA-256 (`Get-FileHash`)>> |
| Pasta usada | <<PREENCHER: caminho da pasta vazia onde o ZIP foi descompactado>> |
| Resultado do CT037-M | <<PREENCHER: Aprovado ou Reprovado>> |

## 2. CT037-M: iniciar, trocar a senha, cadastrar, fechar e reabrir

Conta: Administrador, matrícula 1 (`1 / 01012000`).

| Passo | Capturas | O que se vê | Prova |
|---|---|---|---|
| Pasta vazia, ZIP descompactado | <<PREENCHER: MM01C_01>> | <<PREENCHER>> | <<PREENCHER>> |
| `pip install -r requirements.txt` e `python run.py` | <<PREENCHER: MM01C_02, 03>> | <<PREENCHER>> | <<PREENCHER>> |
| Tela de login e entrada com `1 / 01012000` | <<PREENCHER: MM01C_04, 05>> | <<PREENCHER>> | <<PREENCHER>> |
| Troca obrigatória da senha | <<PREENCHER: MM01C_06, 07>> | <<PREENCHER>> | <<PREENCHER>> |
| Cadastrar um colaborador | <<PREENCHER: MM01C_08, 09>> | <<PREENCHER>> | <<PREENCHER>> |
| Fechar o console (Ctrl+C) | <<PREENCHER: MM01C_10>> | <<PREENCHER>> | <<PREENCHER>> |
| Abrir de novo com `python run.py` | <<PREENCHER: MM01C_11, 12>> | <<PREENCHER>> | <<PREENCHER>> |
| Mesmo cadastro depois de reabrir | <<PREENCHER: MM01C_13>> | <<PREENCHER>> | <<PREENCHER>> |

## 3. Conferência do BUG009 (comissão acima de 100%) na tela

Cadastro de um Comissionado com salário base 1.000,00 e comissão base 150,00; geração da folha do mês; lançamento de vendas 2.000,00.

| Passo | Capturas | O que se vê | Esperado |
|---|---|---|---|
| Cadastro aceito com comissão 150,00 | <<PREENCHER: MM01C_14, 15>> | <<PREENCHER>> | Colaborador cadastrado, sem mensagem de erro de percentual |
| Lançamento de vendas 2.000,00 e folha recalculada | <<PREENCHER: MM01C_16, 17>> | <<PREENCHER>> | Adicional R$ 3.000,00 e total R$ 4.000,00 |

## 4. Lacunas

<<PREENCHER: liste o que não foi capturado, ou escreva "nenhuma">>
