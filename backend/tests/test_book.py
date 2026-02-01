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

def test_get_books_list(client):
    # create book
    client.post("/books", json={
        "title": "List Book",
        "author": "Author",
        "total_quantity": 3
    })

    res = client.get("/books")
    assert res.status_code == 200

    data = res.json()
    assert isinstance(data, list)
    assert len(data) >= 1
