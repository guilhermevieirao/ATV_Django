# MeuTime

Aplicação Django simples para visualizar times de futebol.

## Como rodar do zero em uma máquina nova

### Pré-requisitos
- Python 3.11+ instalado
- Git instalado (opcional)

### Passos

No Windows PowerShell:

```powershell
cd C:\xox
python -m venv venv
.\venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

Depois, acesse:
- Frontend: `http://127.0.0.1:8000/`
- Admin Django: `http://127.0.0.1:8000/admin/`

> Use `0.0.0.0:8000` para permitir acesso de outros dispositivos na mesma rede.

## Estrutura do projeto

```text
xox/
├── .gitignore          # Ignora venv, arquivos de cache e database local
├── README.md           # Instruções de instalação e uso
├── db.sqlite3          # Banco de dados SQLite local (não deve ser versionado)
├── manage.py           # Script de gerenciamento do Django
├── requirements.txt    # Dependências do projeto
├── .vscode/
│   └── tasks.json      # Task do VS Code para iniciar o servidor
├── meutime/
│   ├── __init__.py     # Marca o diretório como pacote Python
│   ├── asgi.py         # Ponto de entrada ASGI
│   ├── settings.py     # Configurações do projeto Django
│   ├── urls.py         # Rotas globais do projeto
│   └── wsgi.py         # Ponto de entrada WSGI
└── times/
    ├── __init__.py     # Marca o app como pacote Python
    ├── admin.py        # Registro do modelo no admin do Django
    ├── apps.py         # Configuração do app `times`
    ├── migrations/     # Arquivos de migração do banco de dados
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── models.py       # Modelo `Team` para os times de futebol
    ├── templates/
    │   └── times/
    │       └── team_list.html  # Página de listagem de times
    ├── tests.py        # Arquivos de teste do Django
    ├── urls.py         # Rotas específicas do app `times`
    └── views.py        # View para exibir a lista de times
```

## O que faz cada parte

- `manage.py`: comando para executar o servidor, criar migrações e gerenciar o projeto.
- `requirements.txt`: lista de dependências do Python usados no projeto.
- `meutime/settings.py`: registra apps, configura banco de dados e templates.
- `meutime/urls.py`: inclui as rotas do app `times` e do admin.
- `times/models.py`: define o modelo `Team` com nome, cidade, ano e estádio.
- `times/admin.py`: registra `Team` no Django Admin para adicionar dados pela interface.
- `times/views.py`: busca os times e renderiza o template de listagem.
- `times/urls.py`: define a rota principal da aplicação.
- `times/templates/times/team_list.html`: página HTML que mostra todos os times cadastrados.

## Usando o VS Code

- Abra o workspace `c:\xox`
- Rode a task `Iniciar Django` no VS Code
- O servidor será iniciado em `0.0.0.0:8000`
