"""The `/tryon` endpoints are an interface only: the try-on lives in pachapp-tryon."""

from __future__ import annotations

import uuid
from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from api.main import create_app
from shared.settings import Settings


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    settings = Settings(
        _env_file=None, data_dir=tmp_path / "data", ml_embed_revision="test-revision"
    )
    with TestClient(create_app(settings)) as test_client:
        yield test_client


def test_capabilities_report_the_try_on_as_disabled(client: TestClient) -> None:
    response = client.get("/tryon/capabilities")
    assert response.status_code == 200
    assert response.json() == {
        "enabled": False,
        "supported_categories": [],
        "max_passes": 0,
        "genders": [],
        "skin_tones": [],
    }


def test_a_new_render_is_refused(client: TestClient) -> None:
    response = client.post("/tryon", json={"garment_ids": [str(uuid.uuid4())]})
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "TRYON_DISABLED"


def test_a_malformed_request_is_still_validated(client: TestClient) -> None:
    response = client.post("/tryon", json={})
    assert response.status_code == 422


def test_no_render_can_be_read(client: TestClient) -> None:
    response = client.get("/tryon/some-render")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "TRYON_NOT_FOUND"
