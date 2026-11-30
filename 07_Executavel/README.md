# 7. Executável

O professor dispensou o executável em 23/11/2026 (evidência: `09_Homologacao/evidencias/resposta_professor_23-11-2026.jpeg`; registro em `01_Requisitos/Registro_de_Aceite_de_Desvios.md`). Mesmo assim, esta pasta traz um **pacote pronto para uso**, para o avaliador abrir o sistema sem montar nada.

O sistema é Python/Flask e roda com `python run.py` dentro de `05_Codigo_Fonte`. Também é possível clicar com o botão direito em `run.py`, escolher *Abrir com* e depois *Python*.

## O que há na pasta
- O ZIP desta pasta: código, testes, banco (`schema.sql`), manuais, `INSTALACAO.md` e `README`. **Não** leva banco de dados, chave secreta nem arquivos temporários.

## Como usar
1. Descompacte o ZIP em uma pasta vazia.
2. Instale o Python 3.10 ou superior (marque *Add Python to PATH*).
3. Abra um terminal na pasta `Projeto_FolhaPagamento/05_Codigo_Fonte` e rode `pip install -r requirements.txt`.
4. Rode `python run.py` e abra http://127.0.0.1:5000. O banco e a chave são criados na primeira execução, em `instance/`.
5. Primeiro acesso: matrícula **1**, senha **01012000**. A troca da senha é obrigatória.

## Como refazer o pacote depois de qualquer mudança no código
Na **raiz do projeto completo** (repositório ou ZIP completo), nesta ordem:

```bash
python verificar_entrega.py     # confere pendências e se este ZIP está igual ao código atual
python empacotar_entrega.py     # refaz este ZIP e gera o ZIP completo da entrega
```

O `verificar_entrega.py` acusa erro se o ZIP desta pasta estiver diferente do código (por exemplo, com uma versão antiga de `regras.py`). Esses dois scripts não vão dentro do pacote, porque ele só tem código, banco, manuais e instalação.

## Teste em pasta limpa
O teste do sistema aberto a partir do ZIP, em pasta vazia, está registrado em `09_Homologacao/Testes_de_Aceitacao.md` (MM01, rodada B de 24/11/2026, e a reexecução no pacote final na mesma seção).
