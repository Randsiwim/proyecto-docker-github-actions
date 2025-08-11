import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    return app.test_client()


def test_hello(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data == b'Hello, Flask is running in a Docker container!'
