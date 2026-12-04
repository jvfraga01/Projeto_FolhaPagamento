# Sequência das Evidências Manuais, rodada C: reexecução do MM01 (CT037-M) no pacote final

Esta rodada repete o CT037-M com o **ZIP executável final** de `07_Executavel/` (versão 1.3.1, com a correção do BUG009), em pasta vazia, e confere na tela o caso da comissão de 150%. Ela complementa a rodada B (`Sequencia_das_Evidencias_MM01B_MM02B.md`), que usou a versão 1.3. Tudo o que for escrito como "visto" tem de ter sido lido na própria imagem; o que não aparecer nas capturas fica como **Lacuna**.

As capturas ficam em `04_Testes/evidencias/Prints/` com o nome `MM01C_NN_<descrição>_HHhMM.png` (NN = posição na sequência).

## 1. Identificação da rodada

| Campo | Valor |
|---|---|
| Data e hora | 02/12/2026. Preparação (versões, tamanho e SHA-256 do ZIP) de 18:20 (MM01C_amb_01) a 18:23 (MM01C_amb_05). Execução do CT037-M de 19:22 (MM01C_01) a 19:31 (MM01C_17). Horários lidos no relógio do Windows e nos nomes dos arquivos |
| Executor | João Vitor Fraga |
| Sistema operacional | Windows 11 Home, versão 25H2 (compilação do sistema operacional 26200.9974), conforme `winver` (MM01C_amb_01) |
| Navegador | Google Chrome 158.0.8127.108 (versão oficial, 64 bits), "O Chrome está atualizado", conforme chrome://settings/help (MM01C_amb_03) |
| Python e Flask | Python 3.13.3 e Flask 3.1.3, conforme `python --version` e `pip show flask` no Windows PowerShell 5.1 (MM01C_amb_02) |
| Pacote testado | `Projeto_FolhaPagamento_Executavel.zip` de `07_Executavel/` (pasta extraída `Projeto_FolhaPagamento_Executavel` em MM01C_01). Tamanho: 65065 bytes (MM01C_amb_04). SHA-256: `CC2B82D1DA7FEA770394AA9DE06D22ADAC821DB6E91E4C9F8DE02C6FC61899A4` (MM01C_amb_05) |
| Pasta usada | `C:\Teste_MMC\Projeto_FolhaPagamento_Executavel\Projeto_FolhaPagamento\05_Codigo_Fonte` (barra de endereço do Explorador em MM01C_01 e painel de detalhes) |
| Resultado do CT037-M | **Aprovado**, com lacunas nas capturas (seção 4): sem as capturas MM01C_02 e MM01C_10, e sem a mensagem de aviso visível em MM01C_06 |

## 2. CT037-M: iniciar, trocar a senha, cadastrar, fechar e reabrir

Conta: Administrador, matrícula 1 (`1 / 01012000`).

| Passo | Capturas | O que se vê | Prova |
|---|---|---|---|
| Pasta vazia, ZIP descompactado | MM01C_01 | Explorador em `...\Teste_MMC\Projeto_FolhaPagamento_Executavel\Projeto_FolhaPagamento\05_Codigo_Fonte`, 12 itens: pastas `app` e `tests`; arquivos `.coveragerc`, `.gitignore`, `atualizar_documentos.py`, `gerar_cobertura.py`, `INSTALACAO.md`, `README.md`, `regras.py` (modificado em 30/11/2026 19:16; os demais em 13/11/2026 22:04), `requirements.txt`, `requirements-dev.txt` e `run.py`. `run.py` selecionado, com o menu "Abrir com > Python". Relógio 19:22 | Pasta recém-extraída (`app` e `tests` com data de 02/12/2026 19:21), com `run.py` e `requirements.txt` e sem a pasta `instance` |
| `pip install -r requirements.txt` e `python run.py` | MM01C_03 (MM01C_02 não foi capturada) | 03: console "Sistema rodando em http://127.0.0.1:5000 (feche esta janela para encerrar)", `Serving Flask app 'app'`, `Debug mode: off`, aviso de servidor de desenvolvimento, `Running on http://127.0.0.1:5000` e `Press CTRL+C to quit`. Relógio 19:24 | O sistema sobe com `run.py` (o log completo, desde as 19:22:36, está em MM01C_09b) |
| Tela de login e entrada com `1 / 01012000` | MM01C_04, 05 | 04: `127.0.0.1:5000/login`, "Acesso ao Sistema", Matrícula e Senha vazias, sem credenciais na tela (19:25). 05: matrícula `1` e senha oculta preenchidas, antes de Entrar (19:25). O log de MM01C_09b registra `POST /login` 401 às 19:25:31 (primeira tentativa recusada) e `POST /login` 302 às 19:25:39 (entrada aceita, seguida de `GET /senha`) | Login sem credenciais expostas; a entrada com a senha inicial é aceita e leva à troca de senha |
| Troca obrigatória da senha | MM01C_06, 06b, 07 | 06: `127.0.0.1:5000/senha`, "Alterar minha senha", campos Senha atual, Nova senha (mín. 6 caracteres) e Confirmar nova senha vazios, menu "Administrador (Admin/RH)" (19:25). A mensagem "Por segurança, troque a senha inicial antes de continuar" não aparece na captura. 06b: os três campos preenchidos (19:25). 07: `127.0.0.1:5000/colaboradores` com "Senha alterada com sucesso." e a lista só com o Administrador (matrícula 1, Padrão, R$ 0,00, Ativo) (19:26) | Depois do login com a senha inicial, o sistema vai direto para `/senha` (log de MM01C_09b: `POST /login` 302, `GET /senha` 200); a senha é trocada e a lista traz só o Administrador |
| Cadastrar um colaborador | MM01C_08, 09 | 08: formulário Novo colaborador com Pedro Kolling, nascimento 01/01/2005, início do contrato 02/12/2026, fim vazio, nível 3 — Comum, salário base 2000, tipo Padrão e o aviso "A senha inicial será a data de nascimento no formato DDMMAAAA" (19:26). 09: "Colaborador cadastrado. Matrícula 2. Senha inicial: data de nascimento (DDMMAAAA)." e a lista com Administrador e Pedro Kolling (Padrão, R$ 2.000,00, Ativo) (19:26) | Cadastro gravado com matrícula 2 antes de fechar o sistema |
| Fechar o console (Ctrl+C) | (nenhuma: MM01C_10 não foi capturada) | Sem captura do fechamento. O log de MM01C_11 começa às 19:28:07, o que mostra um servidor reiniciado (o de MM01C_09b ia até 19:26:46) | **Lacuna** (indireta) |
| Abrir de novo com `python run.py` | MM01C_11, 12 | 11: Explorador (13 itens) com o console aberto de novo, "Sistema rodando em http://127.0.0.1:5000", log novo com `GET /` 302 e `GET /login` 200 às 19:28:07 (relógio 19:28). 12: tela de login com matrícula 1 e a senha nova oculta preenchida (19:28) | O sistema reabre com log novo e volta à tela de login |
| Mesmo cadastro depois de reabrir | MM01C_13, 13b, 13c | 13: `127.0.0.1:5000/colaboradores` sem aviso, com Administrador e Pedro Kolling (matrícula 2, Padrão, R$ 2.000,00, Ativo) (19:28). 13b: console com `POST /login` 302 às 19:28:40 seguido de `GET /colaboradores` 200, sem passar por `/senha`. 13c: a mesma lista de novo (19:29) | O colaborador cadastrado continua na lista depois de reabrir e a senha trocada também persistiu (o login com a senha nova não voltou a pedir a troca) |

## 3. Conferência do BUG009 (comissão acima de 100%) na tela

Cadastro de um Comissionado com salário base 1.000,00 e comissão base 150,00; geração da folha do mês; lançamento de vendas 2.000,00.

| Passo | Capturas | O que se vê | Esperado |
|---|---|---|---|
| Cadastro aceito com comissão 150,00 | MM01C_14, 15 | 14: formulário com Teste comissao 150, nascimento 10/10/2001, início 02/12/2026, nível 3 — Comum, salário base 1000, tipo Comissionado e Comissão base (%) 150 (19:30). 15: "Colaborador cadastrado. Matrícula 3. Senha inicial: data de nascimento (DDMMAAAA).", sem mensagem de erro de percentual, e a linha Teste comissao 150, Comissionado, R$ 1.000,00, comissão 150,00%, Ativo (19:30) | Colaborador cadastrado, sem mensagem de erro de percentual |
| Lançamento de vendas 2.000,00 e folha recalculada | MM01C_15b, 15c, 15d, 16, 17 | 15b: Folha de pagamento de Dezembro/2026, "Nenhuma folha gerada ainda" (19:30). 15c: "Folha de Dezembro/2026: 3 colaborador(es) adicionado(s), 0 removido(s)...", situação ABERTO (prévia), total R$ 3.000,00 (19:30). 15d: Lançamentos de Dezembro/2026, vendas 0,00 para a matrícula 3 (19:31). 16: campo de vendas com 2000 (19:31). 17: "Lançamentos salvos e folha recalculada."; Teste comissao 150 com Salário base R$ 1.000,00, Adicionais R$ 3.000,00, Total R$ 4.000,00; Total exibido R$ 6.000,00 (19:31) | Adicional R$ 3.000,00 e total R$ 4.000,00 |

## 4. Lacunas

- **MM01C_02** (fim do `pip install -r requirements.txt`): não foi capturada.
- **MM01C_10** (console depois do Ctrl+C, com o prompt de volta): não foi capturada. A reinicialização aparece de forma indireta, no log novo de MM01C_11 (19:28:07).
- **MM01C_06**: a tela "Alterar minha senha" aparece, mas a mensagem "Por segurança, troque a senha inicial antes de continuar" não está visível na captura. O redirecionamento para `/senha` após o login está no log (MM01C_09b).
- **Primeira tentativa de login**: o log registra `POST /login` 401 às 19:25:31 e a entrada aceita às 19:25:39; só a tentativa preenchida (MM01C_05) foi capturada.
