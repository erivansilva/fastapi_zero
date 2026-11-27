<<<<<<< HEAD
FastAPI
=======
# fastapi_zero
>>>>>>> aa43d6352099f1e02dfd513965e8d1a513471af0


# fast_zero

API REST feita com **FastAPI**, **SQLAlchemy**, **Pydantic** e autenticação **JWT** (OAuth2 com Argon2 via `pwdlib` e PyJWT)[cite: 1, 2, 5, 6, 7, 8].

## Estrutura do projeto

* `app.py` — inicialização da aplicação FastAPI e registro das rotas
* `settings.py` — leitura das variáveis de ambiente via `pydantic-settings`
* `database.py` — engine do SQLAlchemy e dependência `get_session`
* `models.py` — modelo `User` mapeado como dataclass
* `schema.py` — schemas de requisição, resposta e paginação (`FilterPage`)
* `security.py` — hash/verificação de senha, geração de JWT e `get_current_user`
* `routers/auth.py` — rota de login (`/auth/token`)
* `routers/users.py` — rotas de usuários (`/users`)
* `tests/` — testes automatizados com `pytest` e banco SQLite em memória[cite: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]

## Configuração

Crie um arquivo `.env` na raiz do projeto com as variáveis:

```env
DATABASE_URL=sqlite:///database.db
SECRET_KEY=sua-chave-secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30