from dessert import Order, DessertItem, Candy, Cookie, IceCream, Sundae
from tabulate import tabulate

class DessertShop():

    def user_prompt_candy(self):

        name = input("Enter name of candy: ")

        while True:
            try:
                weight = float(input("Enter weight (lbs): "))
                if weight > 0:
                        break
                else:
                        print("Weight must be positive.")
            except ValueError:
                print("Invalid number.")

        while True:
            try:
                price = float(input("Enter price per pound: "))
                if price > 0:
                    break
                else:
                    print("Price must be positive.")
            except ValueError:
                print("Invalid number.")
        return Candy(name, weight, price)
    
    def user_prompt_cookie(self):

        name = input("Enter type of cookie: ")

        while True:
            try:
                quantity = int(input("Enter number of cookies: "))
                if quantity > 0:
                    break
                else:
                    print("Quantity must be positive.")
            except ValueError:
                print("Invalid number.")

        while True:
            try:
                price = float(input("Enter price per dozen: "))
                if price > 0:
                    break
                else:
                    print("Price must be positive.")
            except ValueError:
                print("Invalid number.")

        return Cookie(name, quantity, price)
    
    def user_prompt_icecream(self):

        name = input("Enter the type of ice cream: ")

        while True:
            try:
                scoops = int(input("Enter the number of scoops: "))
                if scoops > 0:
                    break
                else:
                    print("Scoops must be positive.")
            except ValueError:
                print("Invalid number.")

        while True:
            try:
                price = float(input("Enter the price per scoop: "))
                if price > 0:
                    break
                else:
                    print("Price must be positive.")
            except ValueError:
                print("Invalid number.")

        return IceCream(name, scoops, price)

    def user_prompt_sundae(self):

        name = input("Enter the type of ice cream: ")

        while True:
            try:
                scoops = int(input("Enter the number of scoops: "))
                if scoops > 0:
                    break
                else:
                    print("Scoops must be positive.")
            except ValueError:
                print("Invalid number.")

        while True:
            try:
                price = float(input("Enter the price per scoop: "))
                if price > 0:
                    break
                else:
                    print("Price must be positive.")
            except ValueError:
                print("Invalid number.")

        topping = input("Enter the topping: ")

        while True:
            try:
                topping_price = float(input("Enter the price for the topping: "))
                if topping_price > 0:
                    break
                else:
                    print("Price must be positive.")
            except ValueError:
                print("Invalid number.")

        return Sundae(name, scoops, price, topping, topping_price)
    def get_payment_type(self) -> str:
        while True:
            print("1:CASH\n2:CARD\n3:PHONE")
            choice = input("Enter payment method: ").strip()
            if choice == "1":
                return "CASH"
            elif choice == "2":
                return "CARD"
            elif choice == "3":
                return "PHONE"
            else:
                print("Invalid input. Please choose 1, 2, or 3.")

# Old Main
# def main():
#     neworder = Order()
#     neworder.add(Candy("Candy Corn", 1.5, .25))
#     neworder.add(Candy("Gummy Bears", .25, .35))
#     neworder.add(Cookie("Chocolate Chip", 6, 3.99))
#     neworder.add(IceCream("Pistachio", 2, .79))
#     neworder.add(Sundae("Vanilla", 3, .69, "Hot Fudge", 1.29))
#     neworder.add(Cookie("Oatmeal Raisin", 2, 3.45))
#     for i in neworder:
#         print(i.name)
#     print (f"Total number of items in order: {len(neworder)}")
#     data = []
#     for item in neworder.order:
#         data.append([
#             item.name,
#             f"{item.calculate_cost():.2f}",
#             f"{item.calculate_tax():.2f}"
#         ])
#     data.append([
#     "Subtotal",
#     f"{neworder.order_cost():.2f}",
#     f"{neworder.order_tax():.2f}"])

#     data.append([
#     "Total",
#     f"{neworder.order_cost() + neworder.order_tax():.2f}",
#     ""])

#     data.append([
#     "Total Items",
#     len(neworder.order),
#     ""])
#     print(tabulate(data, headers=["Name", "Cost", "Tax"], tablefmt="fsql"))

def main():
    shop = DessertShop() 
    order = Order()
    
    done: bool = False

    prompt = '\n'.join([
        '',
        '1: Candy',
        '2: Cookie',            
        '3: Ice Cream',
        '4: Sundae',
        '\nWhat would you like to add to the order? (1-4, Enter for done): '
    ])

    while not done:
        choice = input(prompt)

        match choice:
            case '':
                done = True

            case '1':            
                item = shop.user_prompt_candy()
                order.add(item)
                print(f'{item.name} has been added to your order.')

            case '2':            
                item = shop.user_prompt_cookie()
                order.add(item)
                print(f'{item.name} has been added to your order.')

            case '3':            
                item = shop.user_prompt_icecream()
                order.add(item)
                print(f'{item.name} has been added to your order.')

            case '4':            
                item = shop.user_prompt_sundae()
                order.add(item)
                print(f'{item.name} has been added to your order.')

            case _:            
                print('Invalid response: Please enter 1-4 or press Enter to finish\n')
    order.sort()
    payment = shop.get_payment_type()
    order.set_pay_type(payment)
    print(order)
if __name__ == "__main__":
    main()
