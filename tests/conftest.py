import copy

import pytest

from src.app import activities


@pytest.fixture
def reset_activities():
    """Restore in-memory activities after each test."""
    original = copy.deepcopy(activities)
    yield
    activities.clear()
    activities.update(original)
