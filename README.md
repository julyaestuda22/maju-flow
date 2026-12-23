
# Maju Flow

Sistema web de gerenciamento de solicitações, desenvolvido com Python, Flask e SQLite.

## Sobre o projeto

O Maju Flow é uma aplicação desenvolvida para organizar e acompanhar solicitações de forma simples e eficiente.

O sistema permite cadastrar, consultar, atualizar e excluir solicitações, além de acompanhar indicadores em um painel administrativo.

## Funcionalidades

- Cadastro de solicitações.
- Listagem de solicitações.
- Atualização de status.
- Atualização de prioridade e responsável.
- Exclusão de solicitações.
- Dashboard com indicadores.
- Pesquisa e filtros.
- API REST para gerenciamento de solicitações.
- Testes automatizados das operações principais.

## Tecnologias

- Python 3
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Pytest

## Estrutura do projeto

```text
maju-flow/
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── static/
│   └── templates/
├── docs/
├── migrations/
│   └── schema.sql
├── site/
├── tests/
│   └── test_requests.py
├── config.py
├── requirements.txt
└── run.py
```

## Como executar

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd maju-flow
```

### 2. Criar ambiente virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
pip install pytest
```

### 4. Inicializar o banco de dados

```bash
python -m app.init_db
```

### 5. Executar a aplicação

```bash
python run.py
```

Acesse no navegador:

http://127.0.0.1:5000

## Testes automatizados

Execute:

```bash
python -m pytest -v
```

Os testes cobrem:

- Verificação de disponibilidade da API.
- Criação de solicitações.
- Listagem de solicitações.
- Atualização de solicitações.
- Exclusão de solicitações.

## Objetivo

Projeto de portfólio acadêmico com foco em desenvolvimento web, APIs REST, banco de dados relacionais e testes automatizados.

---

**Maju Systems | Maju Flow**
