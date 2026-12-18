from abc import ABC, abstractmethod


# 1. ABSTRACT CLASS (Blueprint that cannot be instantiated directly)
class LibraryItem(ABC):
    def __init__(self, item_id: int, title: str, author: str, available_copies: int):
        self.item_id = item_id
        self.title = title
        self.author = author
        # Leading underscore signals this attribute is protected (Encapsulation)
        self._available_copies = available_copies

    @property
    def available_copies(self) -> int:
        return self._available_copies

    # Abstract methods force every child class to define its own rules
    @abstractmethod
    def get_loan_duration(self) -> int:
        pass

    @abstractmethod
    def calculate_late_fee(self, days_late: int) -> float:
        pass


# 2. CHILD CLASS: Book (Inheritance + Method Overriding)
class Book(LibraryItem):
    def __init__(
        self,
        item_id: int,
        title: str,
        author: str,
        available_copies: int,
        isbn: str,
        genre: str,
    ):
        # Pass shared attributes to the parent constructor
        super().__init__(item_id, title, author, available_copies)
        self.isbn = isbn
        self.genre = genre

    def get_loan_duration(self) -> int:
        return 14  # Books can be borrowed for 14 days

    def calculate_late_fee(self, days_late: int) -> float:
        return days_late * 1.0  # $1 per day late


# 3. CHILD CLASS: Journal (Inheritance + Method Overriding)
class Journal(LibraryItem):
    def __init__(
        self,
        item_id: int,
        title: str,
        author: str,
        available_copies: int,
        issue_number: int,
    ):
        super().__init__(item_id, title, author, available_copies)
        self.issue_number = issue_number

    def get_loan_duration(self) -> int:
        return 3  # Journals have a shorter 3-day loan period

    def calculate_late_fee(self, days_late: int) -> float:
        return days_late * 5.0  # $5 per day late


# 4. SANITY TEST (Polymorphism in action)
if __name__ == "__main__":
    book = Book(
        item_id=1,
        title="Clean Code",
        author="Robert C. Martin",
        available_copies=3,
        isbn="978-0132350884",
        genre="Software Engineering",
    )

    journal = Journal(
        item_id=2,
        title="IEEE Software",
        author="IEEE Computer Society",
        available_copies=2,
        issue_number=42,
    )

    # Both objects sit in the same list and respond to the same method calls differently
    shelf: list[LibraryItem] = [book, journal]

    for item in shelf:
        print(f"Title: {item.title}")
        print(f"  Loan Period: {item.get_loan_duration()} days")
        print(f"  Late Fee (5 days): ${item.calculate_late_fee(5):.2f}")
        print(f"  Available Copies: {item.available_copies}\n")