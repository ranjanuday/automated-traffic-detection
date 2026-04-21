import sys
import os
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False   # important if forms used
    with app.test_client() as client:
        with app.app_context():
            yield client

def test_home(client):
    response = client.get("/", follow_redirects=True)
    assert response.status_code == 200