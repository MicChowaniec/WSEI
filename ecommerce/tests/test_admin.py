def test_admin_requires_login(client):
    response = client.get("/admin", follow_redirects=False)
    assert response.status_code in (302, 307)


def test_admin_access(client):
    client.post(
        "/login",
        data={"email": "admin", "password": "admin"},
    )

    response = client.get("/admin")
    assert response.status_code == 200
    assert "Panel Administratora" in response.text


def test_admin_add_product(client):
    client.post(
        "/login",
        data={"email": "admin", "password": "admin"},
    )

    response = client.post(
        "/admin/add",
        data={"name": "Test Product", "price": "10.00"},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert "Test Product" in response.text
