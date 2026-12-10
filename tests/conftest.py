import pytest
from fastapi.testclient import TestClient

from GerenciadorDeTarefas.App import app


@pytest.fixture
def client():
    return TestClient(app)
