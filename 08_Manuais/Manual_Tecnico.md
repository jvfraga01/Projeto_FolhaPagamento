# Manual Técnico — Sistema de Folha de Pagamento

Versão do sistema: 1.3.1 (A3). Base: `03_Projeto/Documento_de_Arquitetura.md`, `05_Codigo_Fonte/INSTALACAO.md` e o código-fonte.

## 1. Arquitetura
Aplicação web monolítica em camadas, com páginas renderizadas no servidor (Flask + Jinja2) e banco SQLite.

| Camada | Responsabilidade | Arquivos |
|---|---|---|
| Interface | Telas, formulários, tema claro/escuro, impressão | `app/templates/`, `app/static/` |
| Rotas / Controle | Receber requisições, autorizar por nível, validar, orquestrar | `app/auth.py`, `app/colaboradores.py`, `app/folha.py`, `app/__init__.py` |
| Negócio | Cálculo, metas, conversão de dinheiro, validações puras | `app/regras.py` |
| Persistência | Conexão e esquema | `app/db.py`, `app/schema.sql` |

Decisões principais: regras isoladas em módulo puro (testáveis sem banco), cálculo por estratégias registradas em `CALCULADORES`, dinheiro em centavos inteiros, autorização no backend e folha mensal como "fotografia".

## 2. Modelo de dados
Três tabelas (`schema.sql`; cópia em `06_Banco_Dados/schema.sql`).

| Tabela | Conteúdo |
|---|---|
| `colaborador` | Pessoa e login: matrícula (PK, autoincremento), nome, datas, nível (1–3), status (Ativo/Inativo), `senha_hash`, tipo, salário e parâmetros (`percentual_comissao_bp`, `valor_unidade_centavos`) |
| `periodo` | Mês da folha (`ano`, `mes`, `status` ABERTO/FECHADO), único por (ano, mês) |
| `folha` | Uma linha por colaborador e mês, com os valores daquele momento; único por (período, matrícula); `total = salário base + adicionais` |

Convenções: dinheiro em centavos (inteiro); percentuais em pontos-base (5,50% = 550). `CHECK` impede valores negativos.

Percentual de comissão sem teto: `parse_percentual` (`regras.py`) e o `CHECK (percentual_comissao_bp >= 0)` do banco recusam apenas valores negativos (RN005 do T1). Comissão de 150% é válida (base 1.000,00, vendas 2.000,00 → adicional 3.000,00, total 4.000,00; CT058). O teto de 10% existe somente no modo opcional de metas (`REGIME_METAS=1`).

Triggers (imutabilidade de mês fechado, mesmo por acesso direto ao banco): `folha_fechada_no_update`, `folha_fechada_no_delete`, `folha_fechada_no_insert`, `periodo_fechado_no_update` (impede reabrir) e `periodo_fechado_no_delete`. O fechamento ABERTO→FECHADO é permitido.

## 3. Estrutura do código
```
05_Codigo_Fonte/
├── run.py                          inicialização (dois cliques ou `python run.py`)
├── gerar_cobertura.py              testes + cobertura + evidências
├── atualizar_documentos.py         copia os números reais das evidências para os documentos
├── requirements.txt, requirements-dev.txt   dependências
├── app/
│   ├── __init__.py       fábrica do app, sessão, CSRF, CSP, troca obrigatória de senha, filtros, erros
│   ├── auth.py           login, logout, troca de senha, decorators de permissão
│   ├── colaboradores.py  cadastro, alteração, status, redefinição de senha, meus dados
│   ├── folha.py          geração, lançamentos, fechamento, recibo, relatório
│   ├── regras.py         dinheiro, metas e cálculo
│   ├── db.py, schema.sql
│   └── templates/, static/
└── tests/  test_sistema.py, test_correcoes_a3.py
```

Rotas principais: `/login`, `/logout`, `/senha`, `/colaboradores` (+ `/novo`, `/<matricula>/editar|desabilitar|reativar|redefinir-senha`), `/meus-dados`, `/folha` (+ `/gerar`, `/<id>`, `/<periodo>/lancamentos`, `/<periodo>/fechar`), `/minha-folha`, `/relatorio`.

## 4. Segurança
| Controle | Implementação |
|---|---|
| Autorização | `@nivel_exigido(...)` e `@login_obrigatorio`; o nível 3 só acessa a própria folha de mês fechado (matrícula sempre da sessão) |
| Sessão | Cookie HttpOnly, SameSite=Lax, 8 h; usuário revalidado a cada requisição (desabilitado perde o acesso) |
| CSRF | Token em todo POST (`validar_csrf`) |
| Saída | Jinja2 com escape automático; CSP `default-src 'self'` |
| Senhas | Hash scrypt (Werkzeug); senha inicial = data de nascimento, **troca obrigatória no primeiro login** (RF021): a sessão recebe `trocar_senha` e `exigir_troca_de_senha` só libera `/senha`, `/logout` e arquivos estáticos |
| SQL | Sempre parametrizado (`?`) |
| Login | Mensagem genérica; tempo constante com hash falso; a tela não exibe credenciais |

## 5. Dependências
| Item | Versão |
|---|---|
| Python | 3.10 ou superior (verificado no Windows 11 com 3.13.3) |
| Flask | 3.1.3 ou superior (`requirements.txt`) |
| coverage | 7.0 ou superior, só para medir cobertura (`requirements-dev.txt`) |
| SQLite | Embutido no Python |

## 6. Build, execução e deploy
Não há build. Execução local: `python run.py`, em http://127.0.0.1:5000. Instalação das dependências: `python -m pip install -r requirements.txt` (o `run.py` oferece instalar o Flask se faltar). Deploy = copiar a pasta `05_Codigo_Fonte` para a máquina e iniciar. `SECRET_KEY` pode ser definida no ambiente; se ausente, é gerada em `instance/secret.key`. `REGIME_METAS=1` liga o modo opcional de metas.

Pacote de entrega: na raiz do projeto, `python verificar_entrega.py` confere pendências e `python empacotar_entrega.py` refaz o pacote de `07_Executavel/` e o ZIP completo da entrega, sem banco, chave secreta nem arquivos temporários.

## 7. Testes e cobertura
```bash
cd 05_Codigo_Fonte
python -m unittest discover -v
python gerar_cobertura.py          # roda tudo com cobertura e salva em 04_Testes/evidencias/
```
Última medição: <!--A:testes-->80<!--/A--> testes, <!--A:resultado-->OK, nenhum teste falhou<!--/A-->, cobertura <!--A:cobertura-->92%<!--/A--> sobre `app/` (<!--A:data-->30/11/2026 21:12<!--/A-->). Detalhes: `04_Testes/Relatorio_de_Testes.md`.

Métricas e painel são gerados por `atualizar_documentos.py` a partir de `04_Testes/evidencias/saida_unittest.md`. O leitor aceita o log do `unittest -v` (inclusive testes com docstring, que ocupam duas linhas) e o resumo do `pytest` ("N passed"), e nunca devolve "?" como total (BUG010, CT059). Todos os documentos devem citar a mesma execução: depois de qualquer mudança em código ou testes, rode `python gerar_cobertura.py` de novo.

## 8. Manutenção
| Tarefa | Como |
|---|---|
| Novo tipo de remuneração | Escrever a função em `regras.py`, registrar em `CALCULADORES`, incluir o tipo em `schema.sql` (`CHECK` de `tipo`) e em `TIPOS`; criar testes |
| Mudar parâmetros de metas | Constantes no topo de `regras.py` (modo opcional) |
| Validação de percentual | `parse_percentual` só recusa negativos; não reintroduzir teto geral sem aceite do cliente (BUG009) |
| Atualizar números dos documentos | `python gerar_cobertura.py` (chama `atualizar_documentos.py`) |
| Backup/restauração | Copiar `instance/folha.db` |
| Alterar o esquema | Editar `schema.sql` e `06_Banco_Dados/schema.sql` juntos (devem ser idênticos). `CREATE ... IF NOT EXISTS` não altera bancos já criados |
| Regra de mudança | Mudança de regra de negócio em relação ao cliente só entra como padrão com aceite registrado (PGQ) |

## 9. Limitações conhecidas
SQLite com poucas escritas simultâneas; sem cálculo proporcional (pró-rata); sem bloqueio por tentativas de login; verificação apenas no Windows; defeitos conhecidos e suas soluções em `10_Qualidade/Registro_de_Defeitos.md`.
