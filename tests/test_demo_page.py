from fastapi.testclient import TestClient

from index import app


def test_demo_page_is_served_and_shows_both_paths() -> None:
    client = TestClient(app)

    page = client.get("/demo/")

    assert page.status_code == 200
    assert "/transaction-without-jwt" in page.text and "POST /transaction" in page.text
    assert client.get("/demo/demo.js").status_code == 200


def test_demo_assets_contain_no_secret_or_signing_code(isolated_secret) -> None:
    client = TestClient(app)
    assets = client.get("/demo/").text + client.get("/demo/demo.js").text

    assert isolated_secret not in assets
    for forbidden in ("JWT_SECRET", "HMAC", "crypto.subtle", "sign("):
        assert forbidden not in assets


def test_swagger_documents_both_routes_without_auth_parameters() -> None:
    schema = TestClient(app).get("/openapi.json").json()

    assert set(schema["paths"]) >= {"/transaction", "/transaction-without-jwt"}
    for route in ("/transaction", "/transaction-without-jwt"):
        operation = schema["paths"][route]["post"]
        assert "parameters" not in operation and "security" not in operation
    assert "generate_transaction_token.py" in schema["paths"]["/transaction"]["post"]["description"]
