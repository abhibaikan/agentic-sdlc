import sys
import os
import pytest

# Ensure project root is importable
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.app.shortener import ShortenerService


@pytest.fixture
def service(tmp_path):
    db_file = tmp_path / "test.db"
    db_url = f"sqlite:///{db_file}"
    s = ShortenerService(db_url)
    return s


def test_create_and_resolve(service):
    url = service.create("https://example.com")
    assert url.code
    resolved = service.resolve(url.code)
    assert resolved is not None
    assert resolved.target == "https://example.com"
    analytics = service.analytics(url.code)
    assert analytics["hits"] >= 1
