from typing import Iterator

class SequenceIterator:
    def __init__(self, n: int):
        self._n = n
        self._count = 0
        self._a = 0
        self._b = 1

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        if self._count >= self._n:
            raise StopIteration

        value = self._a
        self._a, self._b = self._b, self._a + self._b
        self._count += 1
        return value

    def __repr__(self):
        return f"SequenceIterator(n={self._n})"
def main():
    fib =  SequenceIterator(10
                            )
    print(fib)
    for i in fib:
        print(i)
        print("===================================================================================")


if __name__ == "__main__":
     main()
         

              

