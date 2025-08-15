class Book:

    def __init__(self, title, author, availability=True):
        self.title = title
        self.author = author
        self.availability = availability

    def __str__(self):
        status = "Available" if self.availability else "Checked Out"
        return f"'{self.title}' by {self.author} - {status}"

