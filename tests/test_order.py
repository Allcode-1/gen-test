from tests.helpers import auth_headers, register_and_login

MODULE_PATH = "/api/v1/orders/"


def create_order(
    client,
    access_token: str,
    title: str = "Build API",
    description: str | None = "Generated module smoke test",
) -> dict:
    response = client.post(
        MODULE_PATH,
        json={"title": title, "description": description},
        headers=auth_headers(access_token),
    )
    assert response.status_code == 201, response.json()
    return response.json()


def test_order_crud(client):
    _, tokens = register_and_login(client, username="order_owner")
    access_token = tokens["access_token"]
    created = create_order(client, access_token)

    get_response = client.get(
        f"{MODULE_PATH}{created['id']}",
        headers=auth_headers(access_token),
    )
    patch_response = client.patch(
        f"{MODULE_PATH}{created['id']}",
        json={"title": "Ship API"},
        headers=auth_headers(access_token),
    )
    patched_get_response = client.get(
        f"{MODULE_PATH}{created['id']}",
        headers=auth_headers(access_token),
    )
    delete_response = client.delete(
        f"{MODULE_PATH}{created['id']}",
        headers=auth_headers(access_token),
    )
    missing_response = client.get(
        f"{MODULE_PATH}{created['id']}",
        headers=auth_headers(access_token),
    )

    assert get_response.status_code == 200
    assert get_response.json()["id"] == created["id"]
    assert patch_response.status_code == 200
    assert patch_response.json()["title"] == "Ship API"
    assert patched_get_response.status_code == 200
    assert patched_get_response.json()["title"] == "Ship API"
    assert delete_response.status_code == 204
    assert missing_response.status_code == 404


def test_orders_list_supports_pagination(client):
    _, tokens = register_and_login(client, username="order_viewer")
    access_token = tokens["access_token"]
    _first = create_order(client, access_token, title="First item")
    second = create_order(client, access_token, title="Second item")

    response = client.get(
        f"{MODULE_PATH}?limit=1&offset=1",
        headers=auth_headers(access_token),
    )

    assert response.status_code == 200
    assert [item["id"] for item in response.json()] == [second["id"]]


def test_order_patch_rejects_null_title(client):
    _, tokens = register_and_login(client, username="order_editor")
    access_token = tokens["access_token"]
    created = create_order(client, access_token)

    response = client.patch(
        f"{MODULE_PATH}{created['id']}",
        json={"title": None},
        headers=auth_headers(access_token),
    )

    assert response.status_code == 422


def test_orders_require_authentication(client):
    response = client.get(MODULE_PATH)

    assert response.status_code == 401
