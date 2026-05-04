from fastapi.testclient import TestClient

from src.app import app

client = TestClient(app)


def test_get_activities_returns_seed_data(reset_activities):
    # Arrange
    endpoint = "/activities"

    # Act
    response = client.get(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert isinstance(payload, dict)
    assert "Chess Club" in payload


def test_signup_success(reset_activities):
    # Arrange
    email = "newstudent@mergington.edu"
    endpoint = f"/activities/Chess Club/signup?email={email}"

    # Act
    response = client.post(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert payload["message"] == f"Signed up {email} for Chess Club"


def test_signup_activity_not_found(reset_activities):
    # Arrange
    endpoint = "/activities/Unknown Club/signup?email=someone@mergington.edu"

    # Act
    response = client.post(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 404
    assert payload["detail"] == "Activity not found"


def test_signup_duplicate_email(reset_activities):
    # Arrange
    endpoint = "/activities/Chess Club/signup?email=michael@mergington.edu"

    # Act
    response = client.post(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 400
    assert payload["detail"] == "Student already signed up"


def test_unregister_success(reset_activities):
    # Arrange
    email = "michael@mergington.edu"
    endpoint = f"/activities/Chess Club/unregister?email={email}"

    # Act
    response = client.delete(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 200
    assert payload["message"] == f"Unregistered {email} from Chess Club"


def test_unregister_activity_not_found(reset_activities):
    # Arrange
    endpoint = "/activities/Unknown Club/unregister?email=someone@mergington.edu"

    # Act
    response = client.delete(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 404
    assert payload["detail"] == "Activity not found"


def test_unregister_email_not_signed_up(reset_activities):
    # Arrange
    endpoint = "/activities/Chess Club/unregister?email=notregistered@mergington.edu"

    # Act
    response = client.delete(endpoint)
    payload = response.json()

    # Assert
    assert response.status_code == 404
    assert payload["detail"] == "Student not signed up for this activity"
