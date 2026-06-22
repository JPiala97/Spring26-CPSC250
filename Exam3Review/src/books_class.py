

class Book:

    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f'{self.title:45} {self.author:30} {self.year}'

    def __lt__(self, other):
        # first by year, then author name if years are equal
        if self.year == other.year:
            return self.author < other.author

        return self.year < other.year
