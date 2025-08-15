import tkinter as tk
from Book import Book
from Library import Library

# instantiate library
library = Library()

# instantiate books
b1 = Book('Hatchet', 'Gary Paulsen')
b2 = Book('The River', 'Gary Paulsen')

# add books to library inventory
library.add_book(b1)
library.add_book(b2)

def list_books():
    output.delete(0, tk.END)
    for book in library.books:
        output.insert(tk.END, str(book))

def borrow_book():
    title = title_entry.get()
    library.borrow_book(title)
    list_books()

def return_book():
    title = title_entry.get()
    library.return_book(title)
    list_books()

root = tk.Tk()
root.title("Library System")

title_entry = tk.Entry(root)
title_entry.pack()

borrow_button = tk.Button(root, text="Borrow Book", command=borrow_book)
borrow_button.pack()

return_button = tk.Button(root, text="Return Book", command=return_book)
return_button.pack()

output = tk.Listbox(root, width=50)
output.pack()

list_books()

root.mainloop()
