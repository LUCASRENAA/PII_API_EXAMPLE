# Projeto API PII

Este projeto é uma API Django REST para gerenciar pessoas, incluindo informações como nome, idade, altura, peso e CPF.

## Requisitos

- Python 3.6+
- Django 3.2.x
- djangorestframework

## Instalação

1. Clone o repositório:
   ```sh
   git clone <url-do-repositorio>
   cd api_pii
   ```

2. Instale as dependências:
   ```sh
   pip install -r requirements.txt
   ```

3. Realize as migrações:
   ```sh
   python manage.py migrate
   ```

4. Crie um superusuário (opcional, para acessar o admin):
   ```sh
   python manage.py createsuperuser
   ```

5. Inicie o servidor:
   ```sh
   python manage.py runserver
   ```

## Endpoints

A API principal está disponível em:

- **Admin:**  
  `http://localhost:8000/admin/`

- **Autenticação da API:**  
  `http://localhost:8000/api-auth/`

- **Endpoints de Pessoa:**  
  `http://localhost:8000/testeapp/Pessoa/`

### Exemplos de uso

#### Listar pessoas (GET)

```
GET /testeapp/Pessoa/
```

#### Detalhar pessoa (GET)

```
GET /testeapp/Pessoa/<id>/
```

#### Criar pessoa (POST)

```
POST /testeapp/Pessoa/
Content-Type: application/json

{
  "nome": "João",
  "idade": 30,
  "altura": 1.75,
  "peso": 70.5,
  "cpf": "123.456.789-00"
}
```

#### Atualizar pessoa (PUT)

```
PUT /testeapp/Pessoa/<id>/
Content-Type: application/json

{
  "nome": "João da Silva",
  "idade": 31,
  "altura": 1.75,
  "peso": 71.0,
  "cpf": "123.456.789-00"
}
```

#### Remover pessoa (DELETE)

```
DELETE /testeapp/Pessoa/<id>/
```

## Permissões

- Por padrão, usuários autenticados têm permissões de acordo com o modelo do Django.
- Usuários não autenticados têm acesso somente leitura.

## Observações

- O campo `cpf` é armazenado como texto e não possui validação específica.
- Para autenticação, utilize o endpoint `/api-auth/login/` com usuário e senha do Django.

---

Qualquer dúvida, consulte os arquivos `backend/views.py`, `backend/models.py` e `leak_pii/urls.py`.