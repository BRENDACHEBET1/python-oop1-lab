#!/usr/bin/env python3

class Book:
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")

    def get_page_count(self):
        '''Getter'''
        return self._page_count

    def set_page_count(self, value):
        # validates page_count before storing it
        if type(value) is int and 0 <= value:
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Create a property that controls access to page_count
    page_count = property(get_page_count, set_page_count)
    
    
        