class Account:
    def __init__(self, owner:str ="", balance:float = 0.0 ) ->None:
        self.owner = owner
        self.balance = balance
    def __str__(self)->str:
        return f"Owner: {self.owner} \nBalance: {self.balance}"


def main() ->None:
    pass


if __name__ == "__main__":
    main()
