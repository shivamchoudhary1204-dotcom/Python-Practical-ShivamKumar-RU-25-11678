# ===============================================================
# Name        : Shivam Kumar
# Roll Number : RU-25-11678
# Section     : 3A
# Unit        : 3
# Question No : 3.3
# Title       : OOP Library Management Capstone
# ===============================================================
"""Three interacting classes - Book, Member, Library - with a static ISBN validator,
a classmethod for the default loan period, late-fine calculation, search,
transaction logging and clean error reporting."""

from datetime import date, datetime, timedelta


class LibraryError(Exception):
    """Raised for any business-rule violation (clean error reporting)."""


class Book:
    def __init__(self, isbn, title, author, copies=1):
        if not Book.is_valid_isbn(isbn):
            raise LibraryError(f"Invalid ISBN: {isbn}")
        if copies < 1:
            raise LibraryError("A book needs at least one copy.")
        self.isbn = str(isbn).replace("-", "").replace(" ", "")
        self.title = title
        self.author = author
        self.total_copies = copies
        self.available_copies = copies

    @staticmethod
    def is_valid_isbn(isbn):
        """Validate ISBN-10 or ISBN-13 using the standard check digit."""
        s = str(isbn).replace("-", "").replace(" ", "")
        if len(s) == 10 and s[:9].isdigit() and (s[9].isdigit() or s[9] in "Xx"):
            total = sum((10 - i) * (10 if c in "Xx" else int(c)) for i, c in enumerate(s))
            return total % 11 == 0
        if len(s) == 13 and s.isdigit():
            total = sum(int(c) * (1 if i % 2 == 0 else 3) for i, c in enumerate(s))
            return total % 10 == 0
        return False

    def is_available(self):
        return self.available_copies > 0

    def __str__(self):
        status = f"{self.available_copies}/{self.total_copies} available"
        return f"{self.isbn} | {self.title:<32} | {self.author:<20} | {status}"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}        # isbn -> {"issued": date, "due": date}
        self.fine_balance = 0.0

    def can_borrow(self):
        return len(self.borrowed) < Member.MAX_BOOKS

    def __str__(self):
        return (f"{self.member_id} | {self.name:<14} | borrowed: {len(self.borrowed)}/{Member.MAX_BOOKS} "
                f"| fine due: Rs. {self.fine_balance:.2f}")


class Library:
    LOAN_DAYS = 14            # class-level default loan period
    FINE_PER_DAY = 2.0        # Rs. per late day
    FINE_BLOCK_LIMIT = 100.0  # members owing this much cannot borrow

    def __init__(self, name):
        self.name = name
        self.catalog = {}
        self.members = {}
        self.transactions = []

    # ----- class-level configuration -----
    @classmethod
    def default_loan_days(cls):
        return cls.LOAN_DAYS

    @classmethod
    def set_default_loan_days(cls, days):
        if days < 1 or days > 60:
            raise LibraryError("Loan period must be between 1 and 60 days.")
        cls.LOAN_DAYS = days

    # ----- helpers -----
    def _log(self, action, member_id, isbn, details=""):
        self.transactions.append({"time": datetime.now().strftime("%H:%M:%S"), "action": action,
                                  "member": member_id, "isbn": isbn, "details": details})

    def _get_member(self, member_id):
        if member_id not in self.members:
            raise LibraryError(f"Member '{member_id}' not found.")
        return self.members[member_id]

    def _get_book(self, isbn):
        isbn = str(isbn).replace("-", "").replace(" ", "")
        if isbn not in self.catalog:
            raise LibraryError(f"No book with ISBN {isbn} in the catalog.")
        return self.catalog[isbn]

    # ----- catalog & members -----
    def add_book(self, book):
        if book.isbn in self.catalog:
            raise LibraryError(f"ISBN {book.isbn} already exists.")
        self.catalog[book.isbn] = book
        self._log("ADD_BOOK", "-", book.isbn, book.title)

    def register_member(self, member):
        if member.member_id in self.members:
            raise LibraryError(f"Member ID {member.member_id} already exists.")
        self.members[member.member_id] = member
        self._log("REGISTER", member.member_id, "-", member.name)

    def search(self, keyword):
        keyword = keyword.strip().lower()
        if not keyword:
            raise LibraryError("Search keyword cannot be empty.")
        return [b for b in self.catalog.values()
                if keyword in b.title.lower() or keyword in b.author.lower()]

    # ----- issue / return / fines -----
    def issue_book(self, member_id, isbn, issue_date=None):
        member = self._get_member(member_id)
        book = self._get_book(isbn)
        issue_date = issue_date or date.today()
        if member.fine_balance >= Library.FINE_BLOCK_LIMIT:
            raise LibraryError(f"{member.name} owes Rs. {member.fine_balance:.2f}; clear fines first.")
        if not member.can_borrow():
            raise LibraryError(f"{member.name} has reached the limit of {Member.MAX_BOOKS} books.")
        if book.isbn in member.borrowed:
            raise LibraryError(f"{member.name} already has '{book.title}'.")
        if not book.is_available():
            raise LibraryError(f"'{book.title}' has no available copies.")
        due = issue_date + timedelta(days=Library.default_loan_days())
        book.available_copies -= 1
        member.borrowed[book.isbn] = {"issued": issue_date, "due": due}
        self._log("ISSUE", member_id, book.isbn, f"due {due.isoformat()}")
        return due

    def return_book(self, member_id, isbn, return_date=None):
        member = self._get_member(member_id)
        book = self._get_book(isbn)
        if book.isbn not in member.borrowed:
            raise LibraryError(f"{member.name} has not borrowed '{book.title}'.")
        return_date = return_date or date.today()
        due = member.borrowed.pop(book.isbn)["due"]
        days_late = max(0, (return_date - due).days)
        fine = days_late * Library.FINE_PER_DAY
        member.fine_balance += fine
        book.available_copies += 1
        self._log("RETURN", member_id, book.isbn, f"{days_late} day(s) late, fine Rs. {fine:.2f}")
        return days_late, fine

    def pay_fine(self, member_id, amount):
        member = self._get_member(member_id)
        if amount <= 0:
            raise LibraryError("Payment must be positive.")
        if amount > member.fine_balance:
            raise LibraryError(f"Payment exceeds the fine due (Rs. {member.fine_balance:.2f}).")
        member.fine_balance -= amount
        self._log("PAY_FINE", member_id, "-", f"Rs. {amount:.2f}")


# ================= CLI =================
def build_sample_library():
    lib = Library("City Central Library")
    samples = [("9780132350884", "Clean Code", "Robert C. Martin", 2),
               ("9780262033848", "Introduction to Algorithms", "Thomas H. Cormen", 1),
               ("9780134685991", "Effective Java", "Joshua Bloch", 2),
               ("9780596517748", "JavaScript: The Good Parts", "Douglas Crockford", 1),
               ("9781491946008", "Fluent Python", "Luciano Ramalho", 1)]
    for isbn, title, author, copies in samples:
        lib.add_book(Book(isbn, title, author, copies))
    lib.register_member(Member("M001", "Shivam Kumar"))
    lib.register_member(Member("M002", "Neha Gupta"))
    return lib


def main():
    lib = build_sample_library()
    print(f"Welcome to {lib.name}")
    while True:
        print(f"\n1.Catalog 2.Search 3.Register member 4.Issue 5.Return 6.Pay fine "
              f"7.Member status 8.Transaction log 9.Set loan days (now {Library.default_loan_days()}) 0.Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                for book in lib.catalog.values():
                    print("  " + str(book))
            elif choice == "2":
                results = lib.search(input("  Title or author keyword: "))
                print("\n".join("  " + str(b) for b in results) if results else "  No matching books.")
            elif choice == "3":
                member_id = input("  New member ID: ").strip().upper()
                name = input("  Name: ").strip()
                if not member_id or not name:
                    raise LibraryError("Member ID and name are required.")
                lib.register_member(Member(member_id, name))
                print(f"  Registered {name} as {member_id}.")
            elif choice == "4":
                due = lib.issue_book(input("  Member ID: ").strip().upper(), input("  Book ISBN: ").strip())
                print(f"  Book issued. Due date: {due.strftime('%d-%b-%Y')}")
            elif choice == "5":
                member_id = input("  Member ID: ").strip().upper()
                isbn = input("  Book ISBN: ").strip()
                raw = input("  Days since issue (Enter = return today): ").strip()
                return_date = None
                if raw:
                    try:
                        days = int(raw)
                    except ValueError:
                        raise LibraryError("Days must be a whole number.")
                    member = lib._get_member(member_id)
                    clean = isbn.replace("-", "").replace(" ", "")
                    if clean not in member.borrowed:
                        raise LibraryError(f"{member.name} has not borrowed that book.")
                    return_date = member.borrowed[clean]["issued"] + timedelta(days=days)
                days_late, fine = lib.return_book(member_id, isbn, return_date)
                print(f"  Book returned. Late by {days_late} day(s); fine Rs. {fine:.2f}")
            elif choice == "6":
                member_id = input("  Member ID: ").strip().upper()
                try:
                    amount = float(input("  Amount: "))
                except ValueError:
                    raise LibraryError("Amount must be a number.")
                lib.pay_fine(member_id, amount)
                print("  Payment recorded.")
            elif choice == "7":
                print("  " + str(lib._get_member(input("  Member ID: ").strip().upper())))
            elif choice == "8":
                if not lib.transactions:
                    print("  No transactions yet.")
                for t in lib.transactions:
                    print(f"  {t['time']} {t['action']:<9} member={t['member']:<5} isbn={t['isbn']:<14} {t['details']}")
            elif choice == "9":
                try:
                    days = int(input("  New default loan days: "))
                except ValueError:
                    raise LibraryError("Days must be a whole number.")
                Library.set_default_loan_days(days)
                print(f"  Default loan period is now {Library.default_loan_days()} days.")
            elif choice == "0":
                print("Thank you for visiting the library!")
                break
            else:
                print("  [!] Invalid choice.")
        except LibraryError as err:
            print(f"  [Error] {err}")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram interrupted. Goodbye!")
