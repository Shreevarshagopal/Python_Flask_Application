
from app import app


def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Welcome to Travel Explorer" in response.data


def test_about():
    response = app.test_client().get("/about")
    assert response.status_code == 200
    assert b"About Us" in response.data


def test_destinations():
    response = app.test_client().get("/destinations")
    assert response.status_code == 200
    assert b"Ooty" in response.data


def test_contact():
    response = app.test_client().get("/contact")
    assert response.status_code == 200
    assert b"Contact Us" in response.data

