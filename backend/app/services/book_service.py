from app.repositories import book_repository
from app.models.book_model import book_model
from app.utils.serializer import serialize_mongo

def create_book(data: dict):
    book = book_model(data)
    created = book_repository.create_book(book)
    return serialize_mongo(created)


def get_books():
    books = book_repository.get_all_books()
    return [serialize_mongo(book) for book in books]
