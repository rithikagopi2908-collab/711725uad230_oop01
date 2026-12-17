class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def borrow(self):
        if self.copies <= 0:
            raise ValueError("No copies available to borrow.")
        self.copies -= 1

    def describe(self):
        return f"{self.title} by {self.author} ({self.copies} available)"

    @classmethod
    def from_line(cls, line):
        title, author, copies = line.split(";")
        return cls(title, author, int(copies))

