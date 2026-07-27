import copy

import pytest
from fastapi.testclient import TestClient

from src import app as app_module

ORIGINAL_ACTIVITIES = copy.deepcopy(app_module.activities)


@pytest.fixture(autouse=True)
def reset_activities():
    app_module.activities = copy.deepcopy(ORIGINAL_ACTIVITIES)


def test_duplicate_signup_is_rejected():
    client = TestClient(app_module.app)

    first_response = client.post(
        "/activities/Chess Club/signup?email=newstudent@mergington.edu"
    )
    assert first_response.status_code == 200

    second_response = client.post(
        "/activities/Chess Club/signup?email=newstudent@mergington.edu"
    )

    assert second_response.status_code == 400
    assert "already signed up" in second_response.json()["detail"].lower()
