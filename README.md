# API de Agenda de Contatos

Uma API REST desenvolvida com Flask para gerenciamento de usuários e seus contatos.
O sistema permite autenticação de usuários, criação e manipulação de contatos, além de relacionamento entre tabelas no banco de dados.

## Tecnologias utilizadas

* Python
* Flask
* Flask-Login
* SQLAlchemy
* SQLite
* Bcrypt


## Funcionalidades

### Usuários

* Criar usuário
* Login
* Logout
* Listar usuários
* Buscar usuário por ID
* Atualizar senha
* Deletar usuário


### Contatos

* Criar contato (vinculado ao usuário logado)
* Listar todos os contatos
* Listar contatos do usuário logado
* Buscar contato por ID
* Atualizar contato parcialmente (PATCH)
* Deletar contato


## Autenticação

A autenticação é feita utilizando **Flask-Login**, com controle de sessão.

* O login mantém o usuário autenticado via sessão
* Rotas protegidas utilizam `@login_required`
* O usuário autenticado pode ser acessado via `current_user`


## Modelagem do Banco

### User

* `id` (PK)
* `username` (único, obrigatório)
* `password` (hash)

### Contact

* `id` (PK)
* `name` (obrigatório)
* `email` (único)
* `telephone` (único, obrigatório)
* `favorite` (boolean)
* `user_id` (FK → User)

### Relacionamento

* Um usuário pode ter vários contatos (1:N)
* Cada contato pertence a um único usuário


## Endpoints

### Autenticação

| Método | Rota    | Descrição         |
| ------ | ------- | ----------------- |
| POST   | /login  | Login do usuário  |
| GET    | /logout | Logout do usuário |


### Usuários

| Método | Rota       | Descrição       |
| ------ | ---------- | --------------- |
| POST   | /user      | Criar usuário   |
| GET    | /user      | Listar usuários |
| GET    | /user/id   | Buscar usuário  |
| PUT    | /user/id   | Atualizar senha |
| DELETE | /user/id   | Deletar usuário |


### Contatos

| Método | Rota           | Descrição                      |
| ------ | -------------- | ------------------------------ |
| POST   | /contacts      | Criar contato                  |
| GET    | /contacts      | Listar contatos                |
| GET    | /contacts/id   | Buscar contato                 |
| GET    | /contacts/user | Contatos do usuário logado     |
| PATCH  | /contacts/id   | Atualizar contato parcialmente |
| DELETE | /contacts/id   | Deletar contato                |


## Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone <repo-url>
cd <repo>
```


### 2. Criar ambiente virtual

```bash
python3 -m venv venv
source venv/bin/activate
```


### 3. Instalar dependências

```bash
pip install -r requirements.txt
```


### 4. Rodar a aplicação

```bash
python app.py
```

A API estará disponível em:

```
http://127.0.0.1:5000
```


## Exemplos de requisição

### Criar usuário

```bash
curl -X POST http://localhost:5000/user \
  -H "Content-Type: application/json" \
  -d '{"username": "maria", "password": "123"}'
```


### Login

```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "maria", "password": "123"}'
```


### Criar contato

```bash
curl -X POST http://localhost:5000/contacts \
  -H "Content-Type: application/json" \
  -d '{"name": "João", "email": "joao@email.com", "telephone": "123456", "favorite": false}'
```


## Melhorias futuras

* Implementar autorização completa (isolamento de dados por usuário)
* Padronizar respostas da API
* Separar rotas em módulos
* Adicionar testes automatizados
* Melhorar tratamento de erros

