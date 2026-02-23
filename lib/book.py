#!/usr/bin/env python3

# Book class represents a book in the bookstore
class Book:
    def __init__(self, title, page_count):
        # Initialize book with title and page_count
        self.title = title
        self.page_count = page_count

    # Property getter for page_count
    @property
    def page_count(self):
        return self._page_count

    # Property setter for page_count
    @page_count.setter
    def page_count(self, value):
        # Ensure page_count is an integer
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Method to turn page
    def turn_page(self):
        print("Flipping the page...wow, you read fast!")
    
        