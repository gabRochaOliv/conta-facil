# API de Contas a Pagar

Projeto Django com uma API para cadastrar e gerenciar contas a pagar.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py runserver`

## Admin

Usuário: admin
Senha: 1234

## Dados de teste

O banco `db.sqlite3` já está no repositório com 3 registros cadastrados.

## Rotas da API

| Método | URL                 | Descrição            | Respostas     |
|--------|---------------------|----------------------|---------------|
| GET    | /api/contas/        | Lista as contas      | 200           |
| POST   | /api/contas/        | Cadastra uma conta   | 201, 400      |
| GET    | /api/contas/\<id\>/ | Busca uma conta      | 200, 404      |
| PUT    | /api/contas/\<id\>/ | Altera uma conta     | 200, 400, 404 |
| DELETE | /api/contas/\<id\>/ | Exclui uma conta     | 204, 404      |
