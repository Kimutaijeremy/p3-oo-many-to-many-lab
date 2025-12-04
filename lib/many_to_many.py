class Book:
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, val):
        if not isinstance(val, str) or not val.strip():
            raise Exception()
        self._title = val

    def contracts(self):
        return [c for c in Contract.all if c.book is self]

    def authors(self):
        return list({c.author for c in self.contracts()})


class Author:
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        if not isinstance(val, str) or not val.strip():
            raise Exception()
        self._name = val

    def contracts(self):
        return [c for c in Contract.all if c.author is self]

    def books(self):
        return list({c.book for c in self.contracts()})

    def sign_contract(self, book, date, royalties):
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        return sum(c.royalties for c in self.contracts())


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, val):
        if not isinstance(val, Author):
            raise Exception()
        self._author = val

    @property
    def book(self):
        return self._book

    @book.setter
    def book(self, val):
        if not isinstance(val, Book):
            raise Exception()
        self._book = val

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, val):
        if not isinstance(val, str) or not val.strip():
            raise Exception()
        self._date = val

    @property
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, val):
        if not isinstance(val, int) or val < 0:
            raise Exception()
        self._royalties = val

    @classmethod
    def contracts_by_date(cls, date):
        return [c for c in cls.all if c.date == date]

