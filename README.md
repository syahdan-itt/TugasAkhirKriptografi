# JESON Transaction Integrity API

The prototype compares two transaction-request paths without user accounts or
authentication:

- **A · Plain JSON:** `POST /transaction-without-jwt`
- **B · JWT HS256:** `POST /transaction`

Both use the same five transaction attributes:

```json
{
  "sub": "rekening-001",
  "jti": "demo-0001",
  "iat": 1800000000,
  "exp": 1800000060,
  "amount": 10000
}
```

`sub` and `jti` are non-empty strings. `iat` and `exp` are integer Unix
timestamps in UTC seconds, with `iat < exp`. `amount` is a positive integer
rupiah value within the signed MySQL `INTEGER` range. The timestamp values
above illustrate the shape; generate fresh values for a live request.

Path A sends the object directly as JSON. Path B sends a signed compact JWT in
a JSON wrapper:

```json
{
  "transaction": "<JWT compact>"
}
```

The JWT payload contains exactly the same five attributes. The API does not
accept Bearer tokens, user roles, refresh tokens, a prepare endpoint, or a
second transaction token.

The route contracts and validation schemas are present, but transaction
processing is intentionally deferred to Kanban tasks 009 and 010. Until those
tasks are implemented, valid requests return HTTP 501 rather than a false
success. Examples are in `transaction-without-jwt.json` and
`transaction-with-jwt.json`; the latter contains a placeholder, not a usable
signature.

## Runtime and dependencies

The project targets Python 3.15 or newer. The Docker image uses Python 3.15;
the pinned dependencies are installed from `requirements.txt`. PyJWT handles
the compact JWT and HS256 implementation, and `cryptography` remains available
as a project dependency. The PDF's jwt.io reference is a website, not a Python
library; RFC 7519 and RFC 7518 define the JWT and HS256 standards used here.
`bcrypt` is not used and was removed because password hashing and user
accounts are outside this project's scope.

For a demo or test, `generate_transaction_token.py` creates a synthetic
transaction token locally using a fresh UUID `jti`, the current UTC time, and
an amount of 10,000 rupiah. It reads `JWT_SECRET` from the environment or
`.env`, prints only the compact token, and does not add a token-issuing API
route:

```powershell
.\venv\Scripts\python.exe generate_transaction_token.py
```

Without `DB_HOST`, the local application uses SQLite (`app.sqlite`), and the
request dependency creates a fresh SQLModel session for each request. Docker
Compose configures MySQL using the `MYSQL_*` variables in `.env`; persistence
tests use isolated SQLite databases.

## Running with Docker

Copy the environment template and replace its placeholders. Generate a
random JWT secret of at least 256 bits, then put it in the local, ignored
`.env` file as `JWT_SECRET`:

```powershell
Copy-Item .env.example .env
python -c "import secrets; print(secrets.token_hex(32))"
```

Do not commit `.env` or include its values in logs or test output. Build and
run:

```powershell
docker compose up --build
```

The API is available at <http://localhost:8000>; Swagger UI is at
<http://localhost:8000/docs>. Docker Compose uses MySQL. SQLite is available
for isolated local runs and tests.
