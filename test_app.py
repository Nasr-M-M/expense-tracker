from app import app


def test_expenses_requires_login():
    client = app.test_client()
    response = client.get("/expenses")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_add_requires_login():
    client = app.test_client()
    response = client.post("/add", data={"amount": "5"})
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_delete_requires_login():
    client = app.test_client()
    response = client.post("/delete/1")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_edit_requires_login():
    client = app.test_client()
    response = client.get("/edit/1")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_home_requires_login():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_login_page_is_public():
    client = app.test_client()
    response = client.get("/login")
    assert response.status_code == 200
