"""Conversation starred.

Skip to content
Using Christopher Newport University Mail with screen readers

8 of 1,112
CPSC 250 Exam Review
Inbox

Andrew Farney
Attachments
12:42 AM (22 hours ago)
to bcc: me

Here are the slides plus examples we covered, good luck to everyone on their exam.

Best,
Andrew Farney
 8 Attachments
  •  Scanned by Gmail
"""

"""
Script That

1) Defines a class to hold book data from the books.txt file
    (you choose class name)

    For full credit, create the class in a separate file, and
    load into this file.
    DO NOT FORGET TO 'git add .' and
    confirm your new file is pushed to GitLab

    For almost all credit, you can define the class in this script.

2) defines get_books() function that takes file path as parameter and
returns list of instances of a class you define.

    The books.txt file is a TAB delimited file where the
    author name is given as last, first

    Be sure to split fields title\tauthor\tyear using TAB '\t'

3) given list of instances, print the data for each book using
    print(book).

4) For full credit, the printed list should be ordered by
    year first
    then if year is same, order by author name

    I suggest you skip this ordering at first and code incrementally.



In main part of script,
    call this to load data,
    order as described above,
    and print to screen

"""

import csv
import os
from books_class import Book


def get_books(file_path):
    """
    Reads book data from a CSV file and creates a list of class instances.

    Args:
        file_path (str): The path to the CSV file containing the book data.

    Returns:
        list: A list of instances, with one instance for each row of data
              in the CSV file. Each instance stores attributes corresponding
              to the data in file.
    """
    books = []
    with open(file_path, "rt") as fin:
        reader = csv.reader(fin, delimiter="\t")
        for line in reader:
            if line[0][0] == "#":
                continue
            title = line[0]
            author = line[1]
            year = int(line[2])
            temp = Book(title, author, year)
            #books.append(temp)
            books.append(Book(line[0], line[1], int(line[2])))

    return books


if __name__ == '__main__':

    # Make sure you write this function above
    books = get_books(os.path.join("data", 'books.txt'))
    for book in books:
        print(book)

    #    order list of instances as described above,
    #    (Suggest you skip ordering at first and code incrementally)
    #    and print each instance to screen
    print("\n\n\nSorted:")
    books.sort()
    for book in books:
        print(book)

