"""
Tests for Storm Drains router
Run: pytest test_storm_drains.py -v
"""
import uuid

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def create_storm_drain_helper():
    """Helper to create a new storm drain and return its id"""
    response = client.post(
        "/api/storm-drains/",
        json={
            "drain_id": f"SD-{uuid.uuid4().hex[:8]}",
            "location": "Forbes Ave & Morewood Ave",
            "inlet_type": "curb",
            "capacity_liters_per_second": 120.5,
            "blockage_status": "clear"
        }
    )
    assert response.status_code == 201
    return response.json()["id"]


def test_create_and_get_storm_drain():
    """Test creating a storm drain and retrieving it"""
    storm_drain_id = create_storm_drain_helper()
    response = client.get(f"/api/storm-drains/{storm_drain_id}")
    assert response.status_code == 200
    assert response.json()["location"] == "Forbes Ave & Morewood Ave"


def test_update_storm_drain():
    """Test updating a storm drain"""
    storm_drain_id = create_storm_drain_helper()
    response = client.put(f"/api/storm-drains/{storm_drain_id}", json={"blockage_status": "fully_blocked"})
    assert response.status_code == 200
    assert response.json()["blockage_status"] == "fully_blocked"


def test_delete_storm_drain():
    """Test deleting a storm drain"""
    storm_drain_id = create_storm_drain_helper()
    assert client.delete(f"/api/storm-drains/{storm_drain_id}").status_code == 204
    assert client.get(f"/api/storm-drains/{storm_drain_id}").status_code == 404


def test_filter_and_search():
    """Test filtering and searching storm drains"""
    create_storm_drain_helper()
    response = client.get("/api/storm-drains/?inlet_type=curb&blockage_status=clear&search=Forbes")
    assert response.status_code == 200
    assert response.json()["total"] >= 1


def test_get_nonexistent_storm_drain():
    """Test getting a storm drain that doesn't exist"""
    assert client.get("/api/storm-drains/99999").status_code == 404
