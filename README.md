# Sistema Acadêmico (Django)

Sistema web de gestão acadêmica desenvolvido em **Django 6**, com cadastro de alunos, professores, livros, disciplinas e matrículas. Interface em português com templates HTML e CSS próprios.

## Funcionalidades

Cada módulo possui as operações de **cadastrar, pesquisar, listar, editar e excluir**:

| Módulo | Descrição | URL base |
| --- | --- | --- |
| Alunos | Cadastro de alunos (matrícula como identificador) | `/alunos/` |
| Professores | Cadastro de professores (SIAPE) | `/professores/` |
| Livros | Acervo de livros da biblioteca | `/livros/` |
| Disciplinas | Cadastro de disciplinas | `/disciplinas/` |
| Matrículas | Vínculo entre aluno e disciplina | `/matriculado/` |

Além disso:

- Página inicial: `/`
- Painel administrativo do Django: `/admin/`

## Requisitos

- Python 3.12+
- As dependências estão listadas em `requirements.txt`

## Como executar localmente

```bash
# 1. Clone o repositório
git clone https://github.com/hugosb2/escola.git
cd escola

# 2. Crie e ative um ambiente virtual
python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Aplique as migrações
python manage.py migrate

# 5. (Opcional) Crie um superusuário para acessar /admin/
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver
```

Acesse em <http://127.0.0.1:8000/>.

## Estrutura do projeto

```
.
├── manage.py
├── requirements.txt
├── escola/            # Configurações do projeto (settings, urls, wsgi/asgi)
├── templates/         # Template base compartilhado (base.html)
├── alunos/            # App de alunos
├── professores/       # App de professores
├── livros/            # App de livros
├── disciplinas/       # App de disciplinas
└── matriculado/       # App de matrículas
```

Cada app segue a estrutura padrão do Django: `models.py`, `views.py`, `urls.py`, `migrations/` e `templates/<app>/`.

## Testes

```bash
python manage.py test
```

## Deploy na Vercel

A aplicação está publicada em <https://webhugo-three.vercel.app>.

O deploy usa o runtime `@vercel/python` com a aplicação WSGI em `escola/wsgi.py` (configuração em `vercel.json`). Durante o build, as migrações são aplicadas automaticamente (`python manage.py migrate`).

Variáveis de ambiente configuráveis no projeto da Vercel:

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `SECRET_KEY` | chave de desenvolvimento | Chave secreta do Django |
| `DEBUG` | `True` local / `False` na Vercel | Use `False` em produção |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` | Hosts extras separados por vírgula (na Vercel, `*.vercel.app` já é aceito) |
| `CSRF_TRUSTED_ORIGINS` | vazio | Origens extras para CSRF (na Vercel, `https://*.vercel.app` já é aceito) |

> **Atenção:** o sistema de arquivos das Vercel Functions é efêmero e somente leitura (exceto `/tmp`). Com **SQLite**, os dados inseridos em produção **não persistem** entre execuções. Para uso real, configure um banco gerenciado (Postgres/Neon) e ajuste `DATABASES`.

### Publicar uma nova versão

```bash
npx vercel@latest deploy --prod
```

## Observações

- O projeto usa **SQLite** por padrão. O arquivo `db.sqlite3` não é versionado — ele é criado ao rodar `migrate`.
- As configurações em `escola/settings.py` são de **desenvolvimento** (`DEBUG = True` e `SECRET_KEY` padrão do Django). Antes de publicar em produção, ajuste `DEBUG`, `ALLOWED_HOSTS` e mova a `SECRET_KEY` para uma variável de ambiente.

## Licença

Este projeto está disponível sob a licença MIT.
