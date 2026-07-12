# Guia Completo de Estudos — Git e GitHub

> Do primeiro commit a um fluxo profissional de colaboração.

## 1. Objetivo do guia

Ao concluir este guia, você deverá conseguir:

- explicar claramente a diferença entre Git e GitHub;
- criar e versionar projetos localmente;
- consultar e interpretar o histórico de alterações;
- trabalhar com branches sem medo;
- desfazer alterações com segurança;
- conectar projetos locais ao GitHub;
- clonar, sincronizar e publicar repositórios;
- colaborar usando Pull Requests e Code Review;
- resolver conflitos de merge;
- manter um histórico profissional e compreensível;
- utilizar um fluxo adequado para projetos pessoais e equipes.

---

## 2. Mapa de estudos

| Módulo | Tema | Resultado esperado |
|---|---|---|
| 1 | Fundamentos | Entender versionamento, Git e GitHub |
| 2 | Configuração | Preparar Git, identidade e autenticação |
| 3 | Fluxo local | Usar `init`, `status`, `add` e `commit` |
| 4 | Histórico | Investigar commits e diferenças |
| 5 | Branches | Criar, alternar, unir e excluir branches |
| 6 | Desfazer mudanças | Escolher entre `restore`, `revert` e `reset` |
| 7 | Repositórios remotos | Usar `remote`, `push`, `fetch` e `pull` |
| 8 | GitHub | Criar e organizar repositórios profissionais |
| 9 | Colaboração | Forks, Pull Requests e Code Review |
| 10 | Conflitos | Identificar e resolver conflitos de merge |
| 11 | Boas práticas | Commits, branches, segurança e organização |
| 12 | Recursos profissionais | Rebase, tags, stash, cherry-pick e reflog |
| 13 | Projeto final | Simular um fluxo real de desenvolvimento |

---

# Parte I — Fundamentos

## 3. O que é controle de versão?

Controle de versão é o registro organizado das mudanças realizadas em arquivos ao longo do tempo. Ele permite descobrir o que mudou, quem fez a alteração, por que ela foi feita e retornar a uma versão anterior.

Sem controle de versão, é comum criar arquivos como:

```text
project-final
project-final-2
project-final-now-it-works
project-final-really-final
```

Com Git, essas versões ficam registradas como **commits** dentro do mesmo projeto.

## 4. Git versus GitHub

| Git | GitHub |
|---|---|
| Sistema de controle de versão | Plataforma que hospeda repositórios Git |
| Funciona localmente | Funciona principalmente pela internet |
| Registra alterações e histórico | Facilita backup, colaboração e exposição do projeto |
| É uma ferramenta de linha de comando | Oferece interface web e recursos sociais |
| Não exige conta | Exige conta para publicar e colaborar |

Uma analogia útil:

- **Git** é o mecanismo que controla as versões.
- **GitHub** é um ambiente online onde repositórios Git podem ser armazenados e compartilhados.

O GitHub não substitui o Git. Também existem alternativas como GitLab e Bitbucket.

## 5. Conceitos essenciais

### Repository

Diretório acompanhado pelo Git. Contém os arquivos do projeto e o histórico armazenado na pasta oculta `.git`.

### Working directory

Arquivos que você está editando atualmente.

### Staging area

Área intermediária na qual você escolhe exatamente quais alterações entrarão no próximo commit.

### Commit

Registro permanente de um conjunto de alterações. Um commit possui identificador, autor, data e mensagem.

### Branch

Linha independente de desenvolvimento. Permite trabalhar em uma funcionalidade sem alterar imediatamente a versão principal.

### Remote

Referência para uma cópia remota do repositório, normalmente hospedada no GitHub.

### Fluxo mental básico

```text
Working directory → Staging area → Local repository → Remote repository
       git add          git commit          git push
```

---

# Parte II — Preparação

## 6. Instalação e verificação

No terminal:

```bash
git --version
```

No Windows, o instalador oficial inclui o Git Bash. Durante o aprendizado, você pode utilizar PowerShell, Windows Terminal, Git Bash ou o terminal integrado do VS Code. O mais importante é entender os comandos, não decorar uma interface.

## 7. Configuração inicial

Configure o nome e o e-mail que aparecerão nos commits:

```bash
git config --global user.name "Pablo Costa"
git config --global user.email "your-email@example.com"
```

Configure `main` como nome padrão da branch principal:

```bash
git config --global init.defaultBranch main
```

Confira as configurações:

```bash
git config --global --list
```

O e-mail deve corresponder a um endereço verificado no GitHub para que os commits sejam associados corretamente ao seu perfil. Você também pode usar o e-mail privado `noreply` fornecido pelo GitHub.

## 8. Autenticação no GitHub

As opções mais comuns são:

- autenticação HTTPS usando o gerenciador de credenciais;
- autenticação SSH usando um par de chaves;
- GitHub CLI (`gh auth login`).

Para começar no Windows, HTTPS com Git Credential Manager costuma ser suficiente. SSH é importante em ambientes profissionais e servidores, mas não precisa bloquear os primeiros estudos.

Nunca coloque tokens, senhas ou chaves privadas dentro do repositório.

---

# Parte III — Fluxo local essencial

## 9. Criando o primeiro repositório

```bash
mkdir git-practice
cd git-practice
git init
```

O comando `git init` cria a estrutura interna que transforma o diretório em um repositório Git.

Verifique o estado:

```bash
git status
```

`git status` é o seu painel de controle. Use-o antes e depois de operações importantes.

## 10. Estados de um arquivo

Um arquivo pode estar:

- **untracked**: existe, mas ainda não é acompanhado pelo Git;
- **modified**: já era acompanhado e foi alterado;
- **staged**: está selecionado para o próximo commit;
- **committed**: sua versão foi registrada no histórico local.

## 11. Primeiro commit

Após criar ou editar um arquivo:

```bash
git status
git add README.md
git status
git commit -m "docs: add initial README"
```

Adicionar todos os arquivos modificados:

```bash
git add .
```

Use `git add .` com consciência. Em projetos reais, confira antes com `git status` para evitar adicionar segredos, logs ou arquivos gerados.

## 12. O que um commit deve representar?

Um bom commit registra uma mudança lógica e completa. Exemplos:

- adicionar validação de e-mail;
- corrigir cálculo de desconto;
- documentar instalação do projeto;
- adicionar testes de criação de usuário.

Evite misturar, no mesmo commit, uma correção de bug, uma funcionalidade não relacionada e a formatação de vários arquivos.

## 13. Exercício: histórico de uma calculadora

Crie um repositório chamado `calculator-cli` e faça commits separados:

1. criar `README.md`;
2. criar `calculator.py`;
3. adicionar função de soma;
4. adicionar função de subtração;
5. corrigir ou melhorar a documentação.

Ao final, execute:

```bash
git status
git log --oneline
```

Checkpoint: você deve conseguir explicar por que `git add` e `git commit` são etapas diferentes.

---

# Parte IV — Histórico e inspeção

## 14. Consultando commits

Histórico completo:

```bash
git log
```

Histórico compacto:

```bash
git log --oneline
```

Histórico visual com branches:

```bash
git log --oneline --graph --decorate --all
```

Detalhes de um commit:

```bash
git show <commit-hash>
```

## 15. Comparando alterações

Alterações ainda não adicionadas ao staging:

```bash
git diff
```

Alterações já preparadas:

```bash
git diff --staged
```

Comparar dois commits:

```bash
git diff <commit-a> <commit-b>
```

## 16. Investigando autoria

```bash
git blame path/to/file
```

`git blame` mostra qual commit alterou cada linha pela última vez. O objetivo profissional é investigar contexto, não procurar culpados.

---

# Parte V — Branches e integração

## 17. Por que usar branches?

Branches isolam trabalhos. A branch `main` pode continuar estável enquanto uma funcionalidade é desenvolvida em `feature/user-registration`.

Listar branches:

```bash
git branch
```

Criar e mudar para uma nova branch:

```bash
git switch -c feature/add-division
```

Alternar entre branches:

```bash
git switch main
git switch feature/add-division
```

Comando antigo, ainda muito encontrado em tutoriais:

```bash
git checkout -b feature/add-division
```

Para aprendizado moderno, prefira `git switch` para branches e `git restore` para arquivos.

## 18. Merge

Depois de concluir e commitar a funcionalidade:

```bash
git switch main
git merge feature/add-division
```

Excluir a branch já integrada:

```bash
git branch -d feature/add-division
```

O merge pode ser:

- **fast-forward**: `main` apenas avança até os commits da outra branch;
- **merge commit**: o Git cria um commit que une duas linhas de histórico.

## 19. Nomes de branches

Use nomes descritivos:

```text
feature/user-registration
fix/invalid-email-validation
docs/update-installation-guide
refactor/order-service
```

Evite nomes como `test`, `new`, `branch1` ou `pablo`.

## 20. Exercício de branches

No projeto da calculadora:

1. crie `feature/add-multiplication`;
2. implemente e faça o commit;
3. volte para `main`;
4. confirme que a mudança ainda não está lá;
5. faça o merge;
6. exclua a branch integrada.

Checkpoint: desenhe em papel como `main` e a feature avançaram.

---

# Parte VI — Desfazendo alterações com segurança

## 21. Regra principal

Antes de desfazer algo, responda:

1. A alteração foi apenas feita no arquivo?
2. Já está no staging?
3. Já virou commit?
4. Já foi enviada para um repositório compartilhado?

A resposta determina o comando correto.

## 22. Descartar mudança não preparada

```bash
git restore path/to/file
```

Isso substitui o conteúdo atual pela última versão registrada. A mudança descartada pode ser difícil de recuperar.

## 23. Remover do staging

```bash
git restore --staged path/to/file
```

O arquivo continua alterado, mas deixa de fazer parte do próximo commit.

## 24. Corrigir o último commit

Alterar apenas a mensagem:

```bash
git commit --amend -m "fix: handle division by zero"
```

Adicionar um arquivo esquecido:

```bash
git add path/to/file
git commit --amend --no-edit
```

Evite `amend` em commits já compartilhados, pois ele reescreve o histórico.

## 25. Reverter um commit compartilhado

```bash
git revert <commit-hash>
```

`revert` cria um novo commit que desfaz o efeito de outro. É a escolha mais segura para histórico já enviado e compartilhado.

## 26. Reset

```bash
git reset --soft <commit-hash>
git reset --mixed <commit-hash>
git reset --hard <commit-hash>
```

| Modo | Mantém arquivos? | Mantém staging? | Risco |
|---|---:|---:|---|
| `--soft` | Sim | Sim | Menor |
| `--mixed` | Sim | Não | Moderado |
| `--hard` | Não | Não | Alto |

Não use `reset --hard` como tentativa aleatória de resolver problemas. Ele pode apagar trabalho não commitado.

## 27. Guia rápido de decisão

| Situação | Comando mais comum |
|---|---|
| Descartar mudança de arquivo | `git restore file` |
| Retirar arquivo do staging | `git restore --staged file` |
| Corrigir último commit local | `git commit --amend` |
| Desfazer commit compartilhado | `git revert hash` |
| Reposicionar branch local | `git reset` com cuidado |
| Recuperar referência perdida | `git reflog` |

---

# Parte VII — GitHub e repositórios remotos

## 28. Criando um repositório no GitHub

Para publicar um repositório local existente, crie no GitHub um repositório vazio. Depois:

```bash
git remote add origin https://github.com/username/repository.git
git push -u origin main
```

- `origin` é o nome convencional do remoto principal;
- `-u` estabelece a relação entre a branch local e a remota;
- após isso, normalmente basta executar `git push`.

Confira os remotos:

```bash
git remote -v
```

## 29. Clonando um projeto

```bash
git clone https://github.com/username/repository.git
cd repository
```

`clone` baixa os arquivos, o histórico e configura `origin` automaticamente.

## 30. Fetch, pull e push

### Fetch

```bash
git fetch origin
```

Baixa informações do remoto sem integrar automaticamente as mudanças à branch atual.

### Pull

```bash
git pull
```

Busca e integra as mudanças na branch atual. Conceitualmente, normalmente equivale a `fetch` seguido de integração.

### Push

```bash
git push
```

Envia commits locais ao remoto.

Antes de começar a trabalhar em uma branch compartilhada, sincronize-a. Antes do `push`, confira `status` e o histórico recente.

## 31. Branch remota

Publicar uma nova branch:

```bash
git push -u origin feature/user-registration
```

Depois que ela for integrada e não for mais necessária:

```bash
git push origin --delete feature/user-registration
```

## 32. `.gitignore`

O `.gitignore` define arquivos que o Git não deve acompanhar.

Exemplo para Python:

```gitignore
__pycache__/
*.py[cod]
.venv/
.env
.pytest_cache/
```

Exemplo para Node.js:

```gitignore
node_modules/
dist/
.env
*.log
```

O `.gitignore` não remove arquivos que já foram commitados. Para deixar de acompanhar um arquivo sem apagá-lo localmente:

```bash
git rm --cached path/to/file
```

Se um segredo foi commitado, removê-lo do commit atual não torna o segredo seguro. Revogue ou rotacione a credencial imediatamente.

---

# Parte VIII — Um repositório profissional no GitHub

## 33. Estrutura mínima

Um projeto de portfólio deve considerar:

- `README.md` claro e em inglês;
- `.gitignore` adequado à tecnologia;
- licença, quando apropriado;
- instruções reproduzíveis de instalação;
- variáveis documentadas em `.env.example`, nunca no `.env` real;
- testes e instruções para executá-los;
- commits compreensíveis;
- issues ou roadmap para trabalho futuro.

## 34. README recomendado

```markdown
# Project Name

Short description of the problem and solution.

## Features

## Tech Stack

## Architecture

## Getting Started

## Environment Variables

## Running Tests

## API Documentation

## Future Improvements

## License
```

Evite usar métricas inventadas, declarar produção sem evidência ou apresentar código gerado que você não consegue explicar.

## 35. Licenças

Sem uma licença, outras pessoas não recebem automaticamente permissão para usar, modificar ou distribuir seu código. Licenças comuns incluem MIT, Apache-2.0 e GPL-3.0. Escolha de acordo com o propósito do projeto e, em contexto comercial, confirme as regras da organização.

## 36. Issues e Projects

Uma **Issue** registra uma tarefa, bug, melhoria ou discussão. Um **GitHub Project** organiza issues e Pull Requests em um fluxo visual.

Uma boa issue contém:

- contexto;
- comportamento atual;
- comportamento esperado;
- critérios de aceitação;
- informações técnicas relevantes.

---

# Parte IX — Colaboração profissional

## 37. Pull Request

Uma Pull Request (PR) propõe a integração de mudanças de uma branch em outra. Ela permite revisão, discussão, testes automatizados e registro da decisão.

Fluxo comum:

1. atualizar `main`;
2. criar uma branch;
3. fazer mudanças e commits;
4. publicar a branch;
5. abrir uma Pull Request;
6. receber e aplicar feedback;
7. obter aprovação;
8. integrar a PR;
9. excluir a branch.

## 38. Descrição de PR

```markdown
## What changed

- Added email validation to user registration.
- Added tests for valid and invalid addresses.

## Why

The API previously accepted malformed email addresses.

## How to test

1. Run `pytest`.
2. Send a registration request with an invalid email.

## Notes

No database migration is required.
```

Uma PR deve ser pequena o suficiente para ser revisada com atenção.

## 39. Code Review

Ao revisar código, avalie:

- correção funcional;
- clareza e legibilidade;
- tratamento de erros;
- testes;
- segurança;
- compatibilidade;
- documentação;
- impacto arquitetural.

Comentários devem criticar o código, não a pessoa. Explique o problema e, quando possível, a consequência ou uma alternativa.

## 40. Fork

Um fork é uma cópia de um repositório na sua conta. É comum em projetos open source quando você não possui permissão direta de escrita.

Fluxo simplificado:

1. criar o fork;
2. clonar seu fork;
3. configurar o repositório original como `upstream`;
4. criar uma branch;
5. fazer commits e push;
6. abrir uma PR para o projeto original.

```bash
git remote add upstream https://github.com/original-owner/repository.git
git fetch upstream
```

---

# Parte X — Conflitos de merge

## 41. Por que conflitos acontecem?

Um conflito ocorre quando o Git não consegue decidir sozinho como combinar alterações. O caso mais comum é quando duas branches modificam a mesma região do mesmo arquivo.

Marcadores de conflito:

```text
<<<<<<< HEAD
content from current branch
=======
content from incoming branch
>>>>>>> feature/example
```

## 42. Resolução passo a passo

1. Execute `git status` para identificar os arquivos.
2. Abra cada arquivo com conflito.
3. Entenda as duas intenções.
4. Edite o arquivo para manter o resultado correto.
5. Remova todos os marcadores.
6. Execute testes.
7. Adicione os arquivos resolvidos.
8. Conclua o merge.

```bash
git status
git add path/to/resolved-file
git commit
```

Para cancelar um merge ainda não concluído:

```bash
git merge --abort
```

Não escolha automaticamente “ours” ou “theirs” sem compreender o código. Um resultado sem marcadores pode continuar funcionalmente errado.

## 43. Exercício de conflito controlado

1. Em `main`, crie um arquivo com uma mensagem e faça commit.
2. Crie `feature/change-message`.
3. Altere a mesma linha e faça commit.
4. Volte a `main`, altere essa linha de outra forma e faça commit.
5. Faça merge da feature.
6. Resolva o conflito, teste e conclua.

Checkpoint: explique por que o Git não tinha informação suficiente para escolher uma versão.

---

# Parte XI — Commits e histórico profissional

## 44. Mensagens de commit

Prefira mensagens no imperativo e que expliquem o resultado:

```text
Add user registration endpoint
Fix duplicate appointment validation
Document local development setup
Refactor message routing service
```

Evite:

```text
changes
update
fix stuff
final
now works
```

## 45. Conventional Commits

É uma convenção opcional, útil para padronizar o histórico:

```text
feat: add appointment scheduling
fix: reject duplicate phone numbers
docs: update installation instructions
test: cover invalid email addresses
refactor: extract message classifier
chore: update development dependencies
```

Principais tipos:

| Tipo | Uso |
|---|---|
| `feat` | Nova funcionalidade |
| `fix` | Correção de bug |
| `docs` | Documentação |
| `test` | Testes |
| `refactor` | Mudança interna sem alterar comportamento esperado |
| `chore` | Manutenção e tarefas auxiliares |
| `ci` | Pipeline de integração/entrega |

## 46. Atomic commits

Um commit atômico contém uma única mudança coerente. Deve ser possível entendê-lo, revisá-lo e, idealmente, revertê-lo sem carregar alterações não relacionadas.

Antes do commit:

```bash
git status
git diff
git diff --staged
```

---

# Parte XII — Recursos intermediários e avançados

## 47. Stash

Guarda temporariamente mudanças não commitadas:

```bash
git stash push -m "WIP: user validation"
git stash list
git stash pop
```

`stash` é útil para uma interrupção curta, mas não deve virar armazenamento permanente de trabalho.

## 48. Tags

Tags marcam pontos importantes, como releases:

```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

Versionamento semântico usa, em geral, `MAJOR.MINOR.PATCH`:

- `MAJOR`: mudança incompatível;
- `MINOR`: funcionalidade compatível;
- `PATCH`: correção compatível.

## 49. Rebase

O rebase reaplica commits sobre outra base, produzindo um histórico mais linear:

```bash
git switch feature/example
git fetch origin
git rebase origin/main
```

Ele reescreve commits. Regra prática: não faça rebase de histórico público compartilhado sem um acordo explícito da equipe.

### Interactive rebase

```bash
git rebase -i HEAD~3
```

Permite reorganizar, combinar, editar ou remover commits locais. Pratique apenas em uma branch descartável antes de usar em trabalho importante.

## 50. Cherry-pick

Aplica um commit específico na branch atual:

```bash
git cherry-pick <commit-hash>
```

Use quando realmente precisar transportar uma alteração específica. Não é substituto para um fluxo de integração bem definido.

## 51. Reflog

O reflog registra movimentos locais de referências e pode ajudar a recuperar commits aparentemente perdidos:

```bash
git reflog
```

Depois de localizar o hash:

```bash
git switch -c recovery/<description> <commit-hash>
```

Criar uma branch de recuperação é mais seguro do que executar imediatamente outro reset.

## 52. Bisect

`git bisect` usa busca binária para localizar o commit que introduziu um bug:

```bash
git bisect start
git bisect bad
git bisect good <known-good-commit>
```

Após classificar os commits sugeridos:

```bash
git bisect reset
```

É especialmente poderoso quando existe um teste automatizado capaz de determinar se uma versão está boa ou ruim.

## 53. Hooks e automação

Git hooks executam ações em eventos como commit ou push. Podem formatar código, executar lint ou impedir commits inválidos. Em equipes, ferramentas como `pre-commit`, Husky ou pipelines de CI ajudam a compartilhar essas verificações.

Não confie apenas em hooks locais para controles críticos, pois eles podem não estar instalados ou podem ser ignorados. Repita as verificações importantes na CI.

---

# Parte XIII — Segurança e erros comuns

## 54. Nunca commitar

- `.env` real;
- tokens e API keys;
- senhas;
- chaves SSH privadas;
- certificados privados;
- dumps com dados pessoais;
- arquivos grandes gerados;
- dependências instaladas, como `node_modules`;
- configurações locais da IDE sem utilidade para a equipe.

Use um `.env.example` com nomes de variáveis e valores fictícios:

```dotenv
DATABASE_URL=postgresql://user:password@localhost:5432/app
OPENAI_API_KEY=replace-with-your-key
```

## 55. Erros frequentes

### “Fiz commit na branch errada”

Se ainda não publicou, crie uma branch apontando para o commit e reposicione a branch original com cuidado. Antes de qualquer reset, anote o hash e confira `git status` e `git log`.

### “Meu push foi rejeitado”

Normalmente o remoto possui commits que você ainda não integrou. Use `git fetch`, inspecione a diferença e integre conforme o fluxo da equipe. Não use force push automaticamente.

### “O `.gitignore` não funciona”

Provavelmente o arquivo já está sendo acompanhado. Use `git rm --cached` e faça commit da remoção do índice.

### “Estou em detached HEAD”

Você abriu diretamente um commit, não uma branch. Se produziu trabalho importante, crie uma branch antes de sair:

```bash
git switch -c recovery/my-work
```

### “Apaguei um commit”

Pare de executar comandos destrutivos e consulte `git reflog`.

## 56. Force push

Se uma equipe autorizar reescrita de uma branch pessoal, prefira:

```bash
git push --force-with-lease
```

Ele oferece uma proteção adicional contra sobrescrever atualizações remotas inesperadas. Ainda assim, compreenda o impacto antes de usar.

---

# Parte XIV — Fluxos de trabalho

## 57. Projeto pessoal

Fluxo simples recomendado:

```text
main → feature branch → Pull Request → main
```

Mesmo trabalhando sozinho, abrir PRs em projetos de portfólio treina documentação, revisão e disciplina.

## 58. GitHub Flow

1. `main` permanece integrável;
2. cada mudança nasce em uma branch curta;
3. uma PR promove discussão e validação;
4. verificações automatizadas são executadas;
5. a mudança aprovada é integrada;
6. a branch é removida.

É um bom ponto de partida para aplicações web e equipes com entrega contínua.

## 59. Trunk-based development

Desenvolvedores integram mudanças pequenas e frequentes em uma branch principal, usando branches muito curtas e, quando necessário, feature flags. Reduz divergência, mas exige boa automação e disciplina.

## 60. Gitflow

Usa branches de longa duração como `main` e `develop`, além de branches de feature, release e hotfix. Pode servir a ciclos de release específicos, mas frequentemente adiciona complexidade desnecessária para projetos pequenos e aplicações com entrega contínua.

Não escolha um fluxo por popularidade. Considere frequência de deploy, tamanho da equipe, necessidade de releases paralelas e maturidade da automação.

---

# Parte XV — Plano prático de quatro semanas

## Semana 1 — Fundamentos e commits locais

Estudar:

- controle de versão;
- Git versus GitHub;
- repository, staging e commit;
- `init`, `status`, `add`, `commit`;
- `log`, `show` e `diff`;
- `.gitignore`.

Praticar:

- criar três repositórios descartáveis;
- produzir pelo menos dez commits pequenos;
- consultar o histórico e comparar versões;
- retirar um arquivo do staging;
- descartar uma alteração intencionalmente.

Entrega: repositório local `calculator-cli` com histórico organizado.

## Semana 2 — Branches, merge e recuperação

Estudar:

- branch;
- `switch`;
- merge;
- conflitos;
- `restore`, `revert`, `reset` e `reflog`.

Praticar:

- desenvolver três funcionalidades em branches distintas;
- criar e resolver dois conflitos controlados;
- reverter um commit;
- recuperar um commit em um repositório de teste.

Entrega: calculadora com funcionalidades integradas por branches.

## Semana 3 — GitHub e colaboração

Estudar:

- remote;
- clone;
- push, fetch e pull;
- Pull Requests;
- issues;
- Code Review;
- fork e upstream.

Praticar:

- publicar o projeto;
- abrir issues para melhorias;
- resolver cada issue em uma branch;
- abrir PRs com descrição e instruções de teste;
- revisar as próprias mudanças pelo diff da PR.

Entrega: repositório público com README em inglês e pelo menos três PRs fechadas.

## Semana 4 — Fluxo profissional

Estudar:

- commits atômicos;
- Conventional Commits;
- tags e releases;
- stash;
- rebase local;
- GitHub Flow;
- proteção de segredos.

Praticar:

- criar uma release `v1.0.0`;
- usar stash durante uma troca de contexto;
- executar rebase apenas em branch de laboratório;
- simular contribuição usando fork, se possível com um colega ou segundo repositório;
- adicionar uma verificação automática simples.

Entrega: projeto final com histórico, PRs, release e documentação profissionais.

---

# Parte XVI — Projeto final guiado

## 61. Projeto: Task Manager API

Crie uma API simples de tarefas com Python e FastAPI. O foco do exercício é Git/GitHub; mantenha a regra de negócio pequena.

### Funcionalidades

- criar tarefa;
- listar tarefas;
- buscar tarefa por ID;
- atualizar status;
- excluir tarefa;
- validar entradas;
- testar os principais comportamentos.

### Issues sugeridas

1. `Set up FastAPI project structure`
2. `Add task creation endpoint`
3. `Add task listing endpoint`
4. `Add task retrieval by ID`
5. `Add task status update`
6. `Add task deletion endpoint`
7. `Add validation and error handling`
8. `Add automated tests`
9. `Add Docker configuration`
10. `Document local setup and API usage`

### Regras do exercício

- uma branch por issue;
- commits pequenos e em inglês;
- nenhuma mudança direta em `main`;
- uma PR por issue;
- PR com contexto e instruções de teste;
- testes antes da integração;
- `.env.example` quando necessário;
- README em inglês;
- tag `v1.0.0` ao concluir.

### Critérios de conclusão

- [ ] O repositório pode ser clonado e executado seguindo apenas o README.
- [ ] O histórico explica a evolução do projeto.
- [ ] Todas as funcionalidades foram integradas por PR.
- [ ] Não existem segredos ou arquivos desnecessários.
- [ ] Erros possuem respostas explícitas.
- [ ] Testes podem ser executados com um único comando documentado.
- [ ] Existe uma release `v1.0.0`.
- [ ] Você consegue explicar cada comando usado.

---

# Parte XVII — Folha de consulta rápida

## 62. Comandos essenciais

| Objetivo | Comando |
|---|---|
| Criar repositório | `git init` |
| Clonar repositório | `git clone <url>` |
| Ver estado | `git status` |
| Preparar arquivo | `git add <file>` |
| Preparar tudo | `git add .` |
| Criar commit | `git commit -m "message"` |
| Ver histórico compacto | `git log --oneline` |
| Ver diferenças locais | `git diff` |
| Ver diferenças preparadas | `git diff --staged` |
| Criar e acessar branch | `git switch -c <branch>` |
| Trocar de branch | `git switch <branch>` |
| Integrar branch | `git merge <branch>` |
| Guardar trabalho temporário | `git stash push -m "message"` |
| Ver remotos | `git remote -v` |
| Adicionar remoto | `git remote add origin <url>` |
| Buscar alterações | `git fetch` |
| Buscar e integrar | `git pull` |
| Publicar commits | `git push` |
| Publicar nova branch | `git push -u origin <branch>` |
| Desfazer commit com segurança | `git revert <hash>` |
| Investigar referências locais | `git reflog` |

## 63. Rotina segura antes de um commit

```bash
git status
git diff
git add <intended-files>
git diff --staged
git commit -m "type: clear description"
git log -1 --oneline
```

## 64. Rotina segura antes de um push

```bash
git status
git log --oneline --decorate -5
git fetch origin
git push
```

Adapte a integração das atualizações remotas ao fluxo definido pela equipe.

---

# Parte XVIII — Autoavaliação

## 65. Perguntas teóricas

1. Qual é a diferença entre Git e GitHub?
2. Por que existe uma staging area?
3. Qual é a diferença entre arquivo untracked, modified e staged?
4. O que um commit representa?
5. Por que branches reduzem risco?
6. Qual é a diferença entre merge e rebase?
7. Qual é a diferença entre fetch e pull?
8. Quando `revert` é mais seguro que `reset`?
9. Por que `.gitignore` não remove um arquivo já rastreado?
10. Como recuperar um commit local aparentemente perdido?
11. Por que force push pode prejudicar outra pessoa?
12. O que torna um commit atômico?
13. Por que uma PR pequena é mais fácil de revisar?
14. O que deve ser feito quando uma credencial é commitada?
15. Qual a função de `origin` e `upstream`?

## 66. Desafios práticos

- criar um repositório sem consultar comandos;
- registrar cinco mudanças em commits coerentes;
- criar e integrar uma feature branch;
- provocar e resolver um conflito;
- retirar um arquivo do staging sem perder a mudança;
- reverter um commit publicado;
- publicar uma branch e abrir uma PR;
- clonar o projeto em outra pasta e continuar o trabalho;
- criar e publicar uma tag;
- recuperar uma referência usando reflog em um laboratório.

## 67. Critério de domínio

Você não precisa memorizar todos os comandos. O domínio aparece quando você:

- compreende o estado atual do repositório;
- sabe qual informação consultar;
- prevê o efeito do comando antes de executá-lo;
- evita operações destrutivas por tentativa e erro;
- cria um histórico útil para outras pessoas;
- consegue colaborar sem sobrescrever trabalho alheio.

---

# Parte XIX — Próximos passos

Depois de dominar este guia, avance para:

- GitHub Actions e CI básica;
- branch protection rules;
- templates de Issue e Pull Request;
- `CODEOWNERS`;
- Dependabot e análise de segurança;
- releases automatizadas;
- assinatura e verificação de commits;
- estratégias de monorepo;
- Git LFS para arquivos grandes;
- políticas Git utilizadas pela equipe em que você trabalhar.

O objetivo final não é executar comandos rapidamente. É manter mudanças rastreáveis, reversíveis, revisáveis e seguras.
