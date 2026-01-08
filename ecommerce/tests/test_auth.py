def test_register_and_login(client):
    response = client.post(
        "/register",
        data={"email": "user1", "password": "pass123"},
    )
    assert response.status_code in (200, 302)

    response = client.post(
        "/login",
        data={"email": "user1", "password": "pass123"},
        follow_redirects=False,
    )
    assert response.status_code == 302
