import sys
import os

sys.path.insert(0, os.path.abspath("app"))

import app


def test_home_page():
    app.app.testing = True
    client = app.app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"THE JOURNAL" in response.data

def test_create_blog_post():
    app.app.testing = True
    client = app.app.test_client()

    response = client.post(
        "/post",
        data={
            "title": "Pytest Testing",
            "body": "My first automated POST request test."
        },
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Pytest Testing" in response.data
