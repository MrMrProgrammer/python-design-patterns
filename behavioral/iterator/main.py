class Book:
    def __init__(self, title: str, author: str) -> None:
        self.title = title
        self.author = author

    def __str__(self) -> str:
        return f"{self.title} by {self.author}"


# class BookShelf:
#     def __init__(self) -> None:
#         self.books = []

#     def add_book(self, book: Book):
#         self.books.append(book)

#     def __iter__(self):
#         return BookShelfIterator(self)


# class BookShelfIterator:
#     def __init__(self, bookshelf: BookShelf) -> None:
#         self.bookshelf = bookshelf
#         self.index = 0

#     def __next__(self):
#         if self.index < len(self.bookshelf.books):
#             book = self.bookshelf.books[self.index]
#             self.index += 1
#             return book
#         else:
#             raise StopIteration()


class BookShelf:
    def __init__(self) -> None:
        self.books = []

    def add_book(self, book: Book):
        self.books.append(book)

    def __iter__(self):
        for book in self.books:
            yield book


if __name__ == "__main__":
    shelf = BookShelf()

    shelf.add_book(Book("title 1", "author 1"))
    shelf.add_book(Book("title 2", "author 2"))
    shelf.add_book(Book("title 3", "author 3"))
    shelf.add_book(Book("title 4", "author 4"))
    shelf.add_book(Book("title 5", "author 5"))

    for book in shelf:
        print(book)

    # shelf_iter = iter(shelf)

    # first_book = next(shelf_iter)
    # print(first_book)
    # second_book = next(shelf_iter)
    # print(second_book)
