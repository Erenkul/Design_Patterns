class Book:
    def __init__(self):
        self.id = 0
        self.page_number = 0
        self.edition = 0
        self.name = None
        self.author_name = None
        self.price = 0.0
        self.rate = 0.0
        self.default_book_marker = False
        self.ebook_version = False

    def __str__(self):
        return (f"Book\n{{id={self.id}, page_number={self.page_number}, edition={self.edition},\n"
                f"name={self.name}, author_name={self.author_name},\n"
                f"price={self.price}, rate={self.rate},\n"
                f"default_book_marker={self.default_book_marker}, ebook_version={self.ebook_version}}}")


class BookBuilder:
    def __init__(self):
        self.id = 0
        self.page_number = 0
        self.edition = 0
        self.name = None
        self.author_name = None
        self.price = 0.0
        self.rate = 0.0
        self.default_book_marker = False
        self.ebook_version = False

    @staticmethod
    def start_build(id, page_number, name):
        """Temel değerlerle BookBuilder başlatır"""
        builder = BookBuilder()
        builder.id = id
        builder.page_number = page_number
        builder.name = name
        return builder

    @staticmethod
    def build_book_with_ebook_version(id, page_number, name, ebook_version):
        """Ebook özelliği açık olarak BookBuilder başlatır"""
        builder = BookBuilder()
        builder.id = id
        builder.page_number = page_number
        builder.name = name
        builder.ebook_version = ebook_version
        return builder

    def set_default_book_marker(self, default_book_marker):
        """Kitap ayracı ekleme seçeneği"""
        self.default_book_marker = default_book_marker
        return self  # method chaining

    def build(self):
        """Book nesnesini oluşturur"""
        book = Book()
        book.id = self.id
        book.page_number = self.page_number
        book.edition = self.edition
        book.name = self.name
        book.author_name = self.author_name
        book.price = self.price
        book.rate = self.rate
        book.default_book_marker = self.default_book_marker
        book.ebook_version = self.ebook_version
        return book


if __name__ == "__main__":
    # Örnek kullanım
    book1 = BookBuilder.start_build(1, 432, "Kuzuların Sessizliği").build()
    book2 = BookBuilder.build_book_with_ebook_version(2, 172, "Otomatik Portakal", True).build()
    book3 = BookBuilder.start_build(3, 140, "Psycho").set_default_book_marker(True).build()

    print(book1, "\n")
    print(book2, "\n")
    print(book3)

#builder = BookBuilder.start_build(1, 432, "Kuzuların Sessizliği")
#builder.set_default_book_marker(True)
#book = builder.build()