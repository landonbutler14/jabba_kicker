from abc import ABC, abstractmethod
from tabulate import tabulate
from packaging import Packaging
from payment import Payable, PayType
from combine import Combinable
class DessertItem(ABC, Packaging):
    def __init__(self, name:str="", packaging :str =None) ->None:
        self.name = name
        self.tax_percent: float = 7.25
        self.packaging = packaging
    
    def calculate_tax(self) -> float:
        return round(self.calculate_cost() * self.tax_percent / 100, 2)
    @abstractmethod
    def calculate_cost(self) -> float:
        pass
    def __eq__(self, other):
        return self.calculate_cost() == other.calculate_cost()

    def __ne__(self, other):
        return self.calculate_cost() != other.calculate_cost()

    def __lt__(self, other):
        return self.calculate_cost() < other.calculate_cost()

    def __le__(self, other):
        return self.calculate_cost() <= other.calculate_cost()

    def __gt__(self, other):
        return self.calculate_cost() > other.calculate_cost()

    def __ge__(self, other):
        return self.calculate_cost() >= other.calculate_cost()
    
class Candy(DessertItem):
    def __init__(self, name:str="", candy_weight:float = 0, price_per_pound:float = 0.0) -> None:
        super().__init__(name, packaging ="Bag") #This is calling the constructor from the super class
        self.candy_weight = candy_weight
        self.price_per_pound = price_per_pound
    def calculate_cost(self) -> float:
        return round(self.candy_weight * self.price_per_pound, 2)
    def __str__(self):
        return (
            f"{self.name} ({self.packaging})\n"
            f"-    {self.candy_weight} lbs. @ ${self.price_per_pound}/lb:, "
            f"${self.calculate_cost():.2f}, [Tax: ${self.calculate_tax():.2f}]"
            )    
    def can_combine(self, other: "Candy") -> bool:
        return (isinstance(other, Candy) and
                self.name == other.name and
                self.price_per_pound == other.price_per_pound)

    def combine(self, other: "Candy") -> "Candy":
        if not isinstance(other, Candy):
            raise TypeError("Can only combine with another Candy item")
        self.candy_weight += other.candy_weight
        return self
    
class Cookie(DessertItem):
    def __init__(self, name:str="",quantity:int = 0, price_per_dozen:float = 0.0) ->None:
        super().__init__(name, packaging = "Box")
        self.quantity = quantity
        self.price_per_dozen = price_per_dozen        
    def calculate_cost(self) -> float:
        dozens = self.quantity / 12
        return round(dozens * self.price_per_dozen, 2)
    def __str__(self):
        return (
            f"{self.name} Cookies ({self.packaging})\n"
            f"-    {self.quantity} cookies. @ ${self.price_per_dozen}/dozen:, "
            f"${self.calculate_cost():.2f}, [Tax: ${self.calculate_tax():.2f}]"
            )
    def can_combine(self, other: "Cookie") -> bool:
        return (isinstance(other, Cookie) and
                self.name == other.name and
                self.price_per_dozen == other.price_per_dozen)

    def combine(self, other: "Cookie") -> "Cookie":
        if not isinstance(other, Cookie):
            raise TypeError("Can only combine with another Cookie item")
        self.quantity += other.quantity
        return self
class IceCream(DessertItem):
    def __init__(self, name:str="", scoop_count:int =0, price_per_scoop:float = 0.0) ->None:
        super().__init__(name, packaging = "Bowl")
        self.scoop_count = scoop_count
        self.price_per_scoop = price_per_scoop
    def calculate_cost(self) -> float: 
        return round(self.scoop_count * self.price_per_scoop, 2)
    def __str__(self):
        return (
            f"{self.name} Ice Cream ({self.packaging})\n"
            f"-    {self.scoop_count} scoops. @ ${self.price_per_scoop}/scoop:, "
            f"${self.calculate_cost():.2f}, [Tax: ${self.calculate_tax():.2f}]"
            )
    
class Sundae(IceCream):
    def __init__(self, name:str="", scoop_count:int=0, price_per_scoop:float=0.0, topping_name:str="", topping_price:float=0.0) ->None:
        super().__init__(name, scoop_count, price_per_scoop) #Same thing here but Daisy Chained
        self.topping_name = topping_name
        self.topping_price = topping_price
        self.packaging = "Boat"
    def calculate_cost(self) -> float:
        return round(super().calculate_cost() + self.topping_price, 2)
    def __str__(self):
        return (
            f"{self.topping_name} {self.name} Sundae ({self.packaging})\n"
            f"-    {self.scoop_count} scoops. @ ${self.price_per_scoop}/scoop\n"
            f"-    {self.topping_name} topping @ ${self.topping_price}:, "
            f"${self.calculate_cost():.2f}, [Tax: ${self.calculate_tax():.2f}]"
            )
    
class Order(Payable):
    def __init__(self)->None:
        self.order = []
        self._pay_type = "CASH"
    def add(self, item:DessertItem)->None:
        self.order.append(item)
    def add(self, item):
        if isinstance(item, Combinable):
            for existing in self.order:
                if isinstance(existing, Combinable) and existing.can_combine(item):
                    existing.combine(item)
                    return
        self.order.append(item)
    def __len__(self)->int:
        return len(self.order)
    def __iter__(self):
        self._index = 0
        return self
    def __next__(self):
        if self._index >= len(self.order):
            raise StopIteration
        item = self.order[self._index]
        self._index += 1
        return item
    def order_cost(self):
        total = 0
        for item in self.order:
            total += item.calculate_cost()
        return round(total, 2)
    def order_tax(self):
        total = 0
        for item in self.order:
            total += item.calculate_tax()
        return round(total, 2)

    def __str__(self) -> str:
        data = []

        for item in self.order:
            data.append([
                item.name,
                f"{item.calculate_cost():.2f}",
                f"{item.calculate_tax():.2f}"
            ])

        data.append([
            "Subtotal",
            f"{self.order_cost():.2f}",
            f"{self.order_tax():.2f}"
        ])

        data.append([
            "Total",
            f"{self.order_cost() + self.order_tax():.2f}",
            ""
        ])

        data.append([
            "Total Items",
            len(self.order),
            ""
        ])
        data.append([
            f"Paid with {self._pay_type}",
            "",
            ""
        ])

        return tabulate(data, headers=["Name", "Cost", "Tax"], tablefmt="fsql")
    def to_list(self):
        order_str = str(self)

        lines = order_str.split("\n")

        result = [line.split(",") for line in lines]

        return result
    def get_pay_type(self) -> PayType:
        if self._pay_type not in ["CASH", "CARD", "PHONE"]:
            raise ValueError(f"Invalid payment type: {self._pay_type}")
        return self._pay_type

    def set_pay_type(self, payment_method: PayType) -> None:
        if payment_method not in ["CASH", "CARD", "PHONE"]:
            raise ValueError(f"Invalid payment type: {payment_method}")
        self._pay_type = payment_method
    def sort(self):
        self.order.sort()
        

