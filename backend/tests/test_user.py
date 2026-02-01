import uuid

def unique_email():
    return f"{uuid.uuid4()}@example.com"


def test_create_user_success(client):
    res = client.post("/users", json={
        "name": "Unit Test User",
        "email": unique_email()
    })
    assert res.status_code == 200
    assert "id" in res.json()


def test_create_user_duplicate_email(client):
    email = unique_email()

    client.post("/users", json={
        "name": "Dup User",
        "email": email
    })

    res = client.post("/users", json={
        "name": "Dup User 2",
        "email": email
    })

    assert res.status_code == 400


def test_get_user_success(client):
    create = client.post("/users", json={
        "name": "Get User",
        "email": unique_email()
    })

    user_id = create.json()["id"]
    res = client.get(f"/users/{user_id}")

    assert res.status_code == 200
