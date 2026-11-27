def test_signup_page_renders(client) -> None:
    response = client.get("/signup")

    assert response.status_code == 200
    assert "Create an account" in response.text


def test_login_page_renders(client) -> None:
    response = client.get("/login")

    assert response.status_code == 200
    assert "Log in" in response.text


def test_my_bookings_redirects_anonymous_user_to_login(client) -> None:
    response = client.get("/my-bookings", follow_redirects=False)

    assert response.status_code == 303
    assert response.headers["location"] == "/login"
