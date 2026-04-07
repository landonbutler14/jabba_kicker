from __future__ import annotations

class CustomComplex:
    def __init__(self, real:int|float, imag:int|float):
        self._real:int|float = real
        self._imag:int|float = imag
    def __str__(self) ->str:
        return f"{self._real}+{self._imag}i"
    def __add__(self, other) -> CustomComplex:
        result = CustomComplex(self._real + other, self.imag)
        return result

def main() ->None:
    c1 = CustomComplex(1,2)
    c2 = CustomComplex(3,-4)
    print(f"c1: {c1}"
            )
    print (f"c2: {c2}")






if __name__ == "__main__":
    main()


