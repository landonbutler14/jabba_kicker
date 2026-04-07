class Contact:
    all_contacts: list["Contact"] = []
    def __init__(self, name:str, email:str =""):
        self.name = name
        self.email = email
        Contact.all_contacts.append(self)

class Supplier(Contact):
    def order() ->None:
        print("Order")

def main()->None:
    c = Contact("Amy", "amy@exampmle.com")
    s = Supplier("Betty","betty@example.com")

    print(c.name)

if __name__ == "__main__":
    main()


