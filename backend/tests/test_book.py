def test_create_book_success(client):
    res = client.post("/books", json={
        "title": "Test Book",
        "author": "Tester",
        "total_quantity": 2
    })
    assert res.status_code == 200
    body = res.json()
    assert body["available_quantity"] == 2


def test_get_books(client):
    res = client.get("/books")
    assert res.status_code == 200
    assert isinstance(res.json(), list)
