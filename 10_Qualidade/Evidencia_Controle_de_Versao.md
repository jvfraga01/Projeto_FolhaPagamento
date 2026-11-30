# Evidência de Controle de Versão

Comprova o histórico exigido pelo PGQ (Git, ramo `main`, tags de entrega).

| Item | Valor |
|---|---|
| URL do repositório | https://github.com/jvfraga01/Projeto_FolhaPagamento |
| Ramo principal | `main` |
| Tag da entrega A1 | `v1.2-A1` |
| Tag da entrega A3 (homologada em 25/11/2026) | `v1.3-A3` |
| Commit da tag `v1.3-A3` | be6460a |
| Tag da entrega A3 final (correção do BUG009) | `v1.3.1-A3` |
| Commit da tag `v1.3.1-A3` | <<PREENCHER: hash curto do último commit de conteúdo>> |
| Data da exportação do histórico | <<PREENCHER: data e hora da linha "Exportado em" de `Historico_Git.md` depois de reexportar>> |
| Arquivo com o log completo | `10_Qualidade/Historico_Git.md` |

> A tag `v1.3.1-A3` aponta para o último commit de conteúdo; esta evidência é commitada logo depois. A tag `v1.3-A3` continua no commit homologado e não é movida.

## Como gerar a evidência
Na raiz do repositório clonado, execute `python 10_Qualidade/exportar_historico_git.py`.
Será criado o arquivo `10_Qualidade/Historico_Git.md`
com hash, autor, data e mensagem de cada commit, além da lista de tags e do endereço do repositório remoto.

## Convenção de commits
Mensagens curtas no imperativo, indicando o artefato: `docs: atualiza ERS`, `feat: modo opcional de metas`,
`test: casos de persistência`. Cada integrante deve aparecer como autor dos commits do que produziu.
