data = input("Please Enter an integer: ")
    
try:   
    x = int(data)
    inv = 1/x
    print (f"The inverse of {x} is {inv}")
except ValueError:
    print("Not Valid")
print("======== End of program ====")

def add(num1=1, num2=1):
    return num1 + num2

added = add(5,8)
print(added)
