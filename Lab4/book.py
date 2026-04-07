class Book:
    def __init__(self, title, author):
        self._title = title
        self._author = author

    def __str__(self):
        return f"{self._title} by {self._author}"
    
    def get_title(self) ->str:
        return self._title
    
    def set_title(self, value):
        if type(value) is not str:
            raise TypeError
        elif value == "":
            raise ValueError
        else:
            self._title = value
    
    title = property(get_title, set_title)
    
    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self,value):
        if type(value) is not str:
            raise TypeError
        elif value == "":
            raise ValueError
        else:
            self._author = value
    @property
    def description(self):
        return f"{self._title} was written by {self._author}"


def main():
    my_book = Book("The Way of Kings", "Brandon Sanderson")
    print(my_book)
    
    print(my_book.description)
    #my_book.description = f"{my_book.title} is a book written by {my_book.author}"
    # This line of code won't work because there is no setter for this property
    # in order for it to work you would have to add a setter.
if __name__ == "__main__":
    main()