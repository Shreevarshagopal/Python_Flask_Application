
from app import app

def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Welcome to My Flask Application" in response.data


def test_about():
    response = app.test_client().get("/about")
    assert response.status_code == 200
    assert b"SURESHKUMAR DevOps Class" in response.data


def test_courses():
    response = app.test_client().get("/courses")
    assert response.status_code == 200
    assert b"AWS Cloud Computing" in response.data


def test_contact():
    response = app.test_client().get("/contact")
    assert response.status_code == 200
    assert b"+91 9688023053" in response.data
