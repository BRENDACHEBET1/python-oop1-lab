#!/usr/bin/env python3

class Coffee:
    def __init__(self, price, size):
        self.price = price
        self.size = size

    # size getter
    def get_size(self):
        return self._size

    # size setter with validation
    def set_size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    size = property(get_size, set_size)

    # Method, tip
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price +=1