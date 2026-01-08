def test_cart_requires_login(client):
    response = client.post("/cart/add/1", follow_redirects=False)
    assert response.status_code in (302, 307)


def test_add_to_cart_logged_user(client):
    client.post(
        "/login",
        data={"email": "admin", "password": "admin"},
    )

    response = client.post("/cart/add/1")
    assert response.status_code == 200

    cart = client.get("/cart")
    assert "Keyboard" in cart.text or "Mouse" in cart.text
