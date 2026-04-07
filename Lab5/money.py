class Money:
    def __init__(self, dollars:int = 0, cents:int = 0):
        self.dollars = dollars
        self.cents = cents
        self.normalize()
    def normalize(self):
        if self.cents >= 100:
            self.dollars += self.cents // 100
            self.cents = self.cents % 100
    def __str__(self):
        return f"${self.dollars}.{self.cents:02d}"
    def __add__(self, other):
        return Money(self.dollars + other.dollars, self.cents + other.cents)
    def __mul__(self, other):
        if isinstance(other, int):
            return Money(self.dollars * other, self.cents * other)
        return NotImplemented
    def __rmul__(self, other):
        return self.__mul__(other)
    def __eq__(self, other):
        if self.dollars == other.dollars and self.cents == other.cents:
            return True
        else:
            return False
def main():
    m = Money(5, 1000)
    print(m)
    print("++++++++++++++++++++++++++++++++")
    m1 = Money(3, 50)
    m2 = Money(2, 75)
    print("m1:", m1)
    print("m2:", m2)
    m3 = m1 + m2
    print("m3:", m3) 
    m4 = m1 * 2
    m5 = 3 * m2
    print("m4:", m4)
    print("m5:", m5)
    print(m1 == Money(2, 150))  # Expected: True
    print(m1 == Money(3, 49))   # Expected: False   
if __name__ == "__main__":
    main()
    
