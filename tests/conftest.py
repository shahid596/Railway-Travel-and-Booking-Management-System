import os

import pytest
from fastapi.testclient import TestClient

# The app reads this setting while it is imported. Keep tests independent of a
# developer's local .env file and do not expose or reuse its session secret.
os.environ["SESSION_SECRET_KEY"] = "test-only-session-secret"

from app.main import app  # noqa: E402
from app.dependencies import get_current_user  # noqa: E402


def _anonymous_user():
    return None


@pytest.fixture
def client():
    """Provide an in-process HTTP client for tests of the FastAPI routes."""
    app.dependency_overrides[get_current_user] = _anonymous_user
    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
