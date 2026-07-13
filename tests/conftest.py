from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import app, activities


BASELINE_ACTIVITIES = deepcopy(activities)


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_activities():
    activities.clear()
    activities.update(deepcopy(BASELINE_ACTIVITIES))
    yield
    activities.clear()
    activities.update(deepcopy(BASELINE_ACTIVITIES))
