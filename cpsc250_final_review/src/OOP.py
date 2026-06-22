import csv
import os
#from Book import Books

class Book:
    def __init__(self, title, author, year, publisher):
        self.title = title
        self.author = author
        self.year = year
        self.publisher = publisher

    def __str__(self):
        return f"The book is {self.title} by {self.author} it was published by {self.publisher} in {self.year}"

    def __lt__(self, other):
        if self.author == other.author:
            return self.title < other.title
        return self.author < other.author


def read_data(file_path):
    books = []

    with open(file_path, 'rt') as csvfile:
        csv_reader = csv.reader(csvfile, delimiter='\t')
        for line in csv_reader:
            if line[0][0] == '#':
                continue
            books.append(Book(line[0], line[1], line[2], line[3]))

        books.sort()

        return books

if __name__ == "__main__":
    element_file_path = os.path.join('data', 'books.csv')
    books = read_data(element_file_path)

    for i in books:
        print(i)
    