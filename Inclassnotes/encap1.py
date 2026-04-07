class MyClass:
    def __init__(self, x:str = "public attribute", y:str = "suggested private"):
        self.x = x
    def get_y(self) ->str:
        return self._y
    def set_y(self, value:str) ->None:
        self._y = value

    



def main() ->None:
    obj = MyClass("hello", "world")
    print(obj.x)



if __name__ == "__main__":
    main()