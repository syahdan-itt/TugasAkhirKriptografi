import logging
import re
from datetime import timedelta

import pytest

from tests.factories import make_pair, make_payload, sign, tamper_payload, utc_now

LOGGER = "jeson.rejections"
A, B = "/transaction-without-jwt", "/transaction"


def records(caplog):
    return [r for r in caplog.records if r.name == LOGGER]


def _expired_token() -> str:
    return sign(make_payload(now=utc_now() - timedelta(seconds=120)))


CASES = [
    ("schema-a", A, lambda: {**make_payload(), "amount": "10000"}, "schema_invalid"),
    ("missing-attr-a", A, lambda: {"sub": "x"}, "schema_invalid"),
    ("expired-a", A, lambda: make_payload(now=utc_now() - timedelta(seconds=120)), "transaction_expired"),
    ("token-missing", B, lambda: {}, "token_missing"),
    ("token-empty", B, lambda: {"transaction": ""}, "token_missing"),
    ("extra-field-b", B, lambda: {"transaction": "x", "amount": 1}, "schema_invalid"),
    ("token-garbage", B, lambda: {"transaction": "bukan-jwt-rahasia"}, "token_invalid"),
    ("token-tampered", B, lambda: {"transaction": tamper_payload(make_pair()[1]["transaction"], amount=15_000)}, "token_invalid"),
    ("token-expired", B, lambda: {"transaction": _expired_token()}, "token_expired"),
]


@pytest.mark.parametrize("name,route,build,category", CASES, ids=[c[0] for c in CASES])
def test_each_rejection_is_logged_exactly_once(client, caplog, name, route, build, category) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER)

    response = client.post(route, json=build())

    assert response.status_code == 422
    assert response.json()["category"] == category
    logged = records(caplog)
    assert len(logged) == 1
    message = logged[0].getMessage()
    assert f"route={route} " in message
    assert "status=422" in message
    assert f"category={category}" in message
    assert re.search(r"ts=\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}\+00:00", message)


def test_reused_jti_is_logged_once(client, caplog) -> None:
    _, body = make_pair()
    assert client.post(B, json=body).status_code == 200
    caplog.set_level(logging.INFO, logger=LOGGER)

    response = client.post(B, json=body)

    assert response.json()["category"] == "jti_reused"
    assert len(records(caplog)) == 1
    assert "category=jti_reused" in records(caplog)[0].getMessage()


def test_successful_requests_are_not_logged_as_rejections(client, caplog) -> None:
    caplog.set_level(logging.INFO, logger=LOGGER)

    assert client.post(A, json=make_payload()).status_code == 200
    assert client.post(B, json=make_pair()[1]).status_code == 200

    assert records(caplog) == []


def test_logs_and_responses_never_contain_tokens_secrets_or_raw_bodies(
    client, caplog, isolated_secret
) -> None:
    caplog.set_level(logging.DEBUG)
    token = make_pair()[1]["transaction"]
    bodies = [
        {"transaction": token[:-3] + "abc"},
        {"transaction": "bukan-jwt-rahasia"},
        {**make_payload(sub="sub-rahasia"), "amount": "x"},
    ]

    responses = [client.post(B, json=bodies[0]), client.post(B, json=bodies[1]), client.post(A, json=bodies[2])]

    output = caplog.text + " ".join(r.text for r in responses)
    for sensitive in (token, token[:-3], "bukan-jwt-rahasia", "sub-rahasia", isolated_secret):
        assert sensitive not in output
