from decimal import Decimal


class InvalidWithDrawal(ValueError):
    def __init__(self)->None:
        super().__init__(f"The account does not have suffienent funds")

class BankAccount:
    def __init__(self, balance:Decimal = Decimal(0.0))->None:
        self._balance = balance
    def __str__(self) ->str:
        return f"The balance is {self._balance:.2f}"
    def withdrawal(self, amount:Decimal) ->None:
        if self._balance < amount:
            raise InvalidWithDrawal
        else:
            self._balance = self._balance - amount
    def deposit(self, amount:Decimal)->None:
        if amount < 0:
            raise ValueError
        else:
            self._balance = self._balance + amount

def main()->None:
    b = BankAccount(Decimal("1000"))
    print(b)
    print(b._balance)
    try:
        b.withdrawal(Decimal("1100"))
        print(b)
    except InvalidWithDrawal as ex:
        print(f"Error: {ex}")
    
    amount_to_add = input("Enter amount to add to b:")
    try:
        new_balance = b.deposit(Decimal(amount_to_add))
        print(b)

    except ValueError:
        print("Invalid Input")
    
if __name__ == "__main__":
    main()

