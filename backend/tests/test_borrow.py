import uuid


def unique_email():
    return f"{uuid.uuid4()}@example.com"


def test_borrow_and_return_flow(client):
    # create user
    user_res = client.post("/users", json={
        "name": "Borrow User",
        "email": unique_email()
    })
    assert user_res.status_code == 200
    user = user_res.json()
    assert "id" in user

    # create book
    book_res = client.post("/books", json={
        "title": "Borrow Book",
        "author": "Author",
        "total_quantity": 1
    })
    assert book_res.status_code == 200
    book = book_res.json()
    assert "id" in book

    # borrow
    borrow_res = client.post("/borrow", json={
        "user_id": user["id"],
        "book_id": book["id"]
    })
    assert borrow_res.status_code == 200
    borrow = borrow_res.json()
    assert "id" in borrow
    assert borrow["status"] == "BORROWED"

    # return
    return_res = client.post(f"/borrow/return/{borrow['id']}")
    assert return_res.status_code == 200
    returned = return_res.json()
    assert returned["status"] in ["RETURNED", "LATE"]


def test_borrow_book_out_of_stock(client):
    # create user
    user = client.post("/users", json={
        "name": "No Stock User",
        "email": unique_email()
    }).json()

    # create book with 0 quantity
    book = client.post("/books", json={
        "title": "Empty Book",
        "author": "Author",
        "total_quantity": 0
    }).json()

    # try borrow
    res = client.post("/borrow", json={
        "user_id": user["id"],
        "book_id": book["id"]
    })
    assert res.status_code == 400


def test_return_book_twice(client):
    # create user
    user = client.post("/users", json={
        "name": "Double Return",
        "email": unique_email()
    }).json()

    # create book
    book = client.post("/books", json={
        "title": "Double Book",
        "author": "Author",
        "total_quantity": 1
    }).json()

    # borrow
    borrow = client.post("/borrow", json={
        "user_id": user["id"],
        "book_id": book["id"]
    }).json()

    # first return
    first = client.post(f"/borrow/return/{borrow['id']}")
    assert first.status_code == 200

    # second return should fail
    second = client.post(f"/borrow/return/{borrow['id']}")
    assert second.status_code == 400

def test_get_borrow_not_found(client):
    fake_id = "000000000000000000000000"
    res = client.get(f"/borrow/{fake_id}")
    assert res.status_code == 404
