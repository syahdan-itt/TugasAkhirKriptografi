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

## Behaviour

| Request | A · plain JSON | B · JWT HS256 |
|---|---|---|
| Valid | 200 | 200 (same response body shape as A, no raw token) |
| Amount changed to another positive value | 200, accepted: A cannot prove integrity | 422 `token_invalid`: the signature no longer matches |
| Missing/malformed/invalid/expired token | – | 422 (`token_missing`, `token_invalid`, `token_expired`) |
| Wrong schema | 422 `schema_invalid` | 422 |
| Same token sent twice (functional mode) | accepted (stateless control) | second use 422 `jti_reused`, one transaction and one jti stored |

Success body for both: `{"status": "accepted", "transaction": {...five attributes...}}`.
Both paths apply the same data rules after schema validation: not expired, `iat`
not in the future, lifetime at most 60 seconds. Every rejection writes one log
line (`jeson.rejections`: time, route, status, category) with no token, secret or
raw body. Integrity is not confidentiality: the JWT payload is readable, and
no user identity or account ownership is established.

## Synthetic data and demo

Create a fresh, valid synthetic JWT locally (needs `JWT_SECRET`; there is no
public token-issuing endpoint):

```powershell
python generate_transaction_token.py
```

- **Swagger:** <http://localhost:8000/docs>, try both routes without logging in.
- **HTML demo:** <http://localhost:8000/demo/>. Paste a fresh token; the page
  sends original and changed data to A and B. It holds no secret and cannot
  sign. Use a new token per attempt, because B accepts each `jti` once.

## Server modes

`TRANSACTION_MODE` is read when the server starts (clients cannot switch it):

- `functional` (default): B stores the transaction and `jti` atomically and
  rejects reuse.
- `benchmark`: no database access on either path, used for k6 measurements.
  Results say nothing about storage cost.

## Tests

```powershell
python -m pytest -q
```

Tests use a temporary random secret and in-memory SQLite, never `.env` or team
data. MySQL integration variants run when `TEST_MYSQL_URL` points to a disposable
database whose name contains `test`; otherwise they are skipped.

## Benchmark

See `benchmark/PROTOKOL.md` (environment and protocol), `benchmark/results/`
(raw data and median table) and `benchmark/PAPER.md` (paper check, case and
result tables). Reproduce with Docker:

```bash
bash benchmark/run-ab.sh
python benchmark/summarize.py benchmark/results/raw.jsonl
```

`test_transaction.js` is the k6 script (`TARGET=a|b`, `VUS`, `DURATION`).
Measured on one laptop with a single worker, B's mean latency was about
59–66% higher than A's and throughput about 37–40% lower (median of 3 runs,
60 s each); these are host-specific figures, not a general claim.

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
