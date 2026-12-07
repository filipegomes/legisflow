# LegisFlow — instruções para o Claude Code

App Frappe para Câmaras Municipais brasileiras (processo legislativo, núcleo institucional e módulos futuros). Produto comercial: núcleo obrigatório + módulos opcionais, um Site Frappe por Câmara.

Responda sempre em português do Brasil.

## Ambiente

- Frappe **v16** (branch `version-16`), Python 3.14, Node 24, MariaDB 11.8.
- Bench: `~/frappe/legisflow-bench`
- Este app: `~/frappe/legisflow-bench/apps/legisflow`
- Site de desenvolvimento: `legisflow.localhost` (developer_mode ativo)

## Limites de edição

- Edite **somente** arquivos dentro de `apps/legisflow`.
- `apps/frappe` (e qualquer outro app de terceiros) é **somente leitura**: use como referência do comportamento da v16, nunca altere.
- Nunca edite `sites/*/site_config.json` nem `common_site_config.json` sem pedido explícito; eles podem conter segredos.
- Peça confirmação antes de: `bench drop-site`, `bench reinstall`, `bench --site ... uninstall-app`, `git push --force`, `git reset --hard` ou qualquer comando que apague dados.
- Nunca versione credenciais, backups de banco ou dados reais. Use apenas dados fictícios em testes e exemplos.

## Convenções de nomes (decisão aprovada)

- DocTypes e campos do domínio em **português**; `fieldname` em `snake_case` sem acentos (`numero_proposicao`, `data_protocolo`).
- Funções e classes utilitárias de código em **inglês**.
- Rótulos e mensagens ao usuário em pt-BR, sempre via `_("...")` (Python) ou `__("...")` (JS).
- Modules e apps em `snake_case`.
- Nomes de DocTypes e Modules **sem acento nem cedilha** (`Configuracao Institucional`, `Nucleo`): o Frappe usa o nome para criar pastas e módulos Python. O nome acentuado aparece na tela pela tradução pt-BR.
- Confira o `fieldname` gerado a partir do label (inclusive em Section Break): o Frappe mantém acentos.
- Nomeação de registros: Naming Rule "Expression (Old Style)", com pontos (`PARL-.#####`). Não usar `format:`.
- DocTypes centrais do Frappe (User, Role) não aceitam Custom Field pela interface: criar DocType próprio com Link.

## Princípios técnicos

1. Ordem de preferência: recurso nativo do Frappe → configuração → código no app (controllers, hooks) → **nunca** alterar o core.
2. Regras de integridade e segurança ficam no **servidor** (controller). Client Script é só experiência de uso.
3. Verifique permissões também em métodos `@frappe.whitelist()`, relatórios e background jobs. Evite `ignore_permissions=True`; se for inevitável, justifique em comentário e limite o escopo.
4. Não crie campos, estados ou abstrações por antecipação: modele só o que a regra de negócio confirmada exige.
5. Mudanças de dados em produção usam patches (`patches.txt`), idempotentes quando possível. O Frappe não faz rollback de schema.
6. Código compartilhado (auditoria, classificação de informação, notificações) fica em Module próprio, para poder ser extraído depois.
7. Em dúvida sobre API, hook ou evento, confira o código em `apps/frappe` antes de afirmar.

## DocTypes

- Crie e altere DocTypes preferencialmente pelo Desk (developer_mode exporta o JSON para o app). Se editar o JSON à mão, rode `bench --site legisflow.localhost migrate`.
- Todo DocType novo responde ao checklist de `03-PADROES_FRAPPE.md` (fonte de verdade, ciclo de vida, permissões, classificação, importação/exportação).

## Comandos úteis

```bash
bench start                                           # sobe o ambiente (http://legisflow.localhost:8000)
bench --site legisflow.localhost migrate              # aplica mudanças de schema e patches
bench --site legisflow.localhost clear-cache
bench build --app legisflow                           # recompila assets JS/CSS
bench --site legisflow.localhost console              # console Python com o site carregado
bench --site legisflow.localhost run-tests --app legisflow
```

Para rodar testes, o site precisa de `allow_tests` ativo:
`bench --site legisflow.localhost set-config allow_tests true`

## Git

- `main` é estável. Trabalhe em branch por funcionalidade (`feat/...`, `fix/...`, `docs/...`) e integre via Pull Request.
- Commits pequenos, mensagem clara em português.
- Escrever o código não é validá-lo: só considere algo validado depois que o Filipe executar e confirmar.
