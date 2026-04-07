from typing import Final

def main() ->None:
    HEART:Final[int] = 1
    DIAMOND:Final[int] = 2
    CLUB:Final[int] = 3
    SPADE:Final[int] = 4

    card1 = (DIAMOND,5)
    card2= (SPADE, 9)
    
    print( f"Compare card 1 and card 2: ")
    if (card1[0] == card2[0] and card1[1] == card2[1]):
        print( f"The two cards are the same")

    else:
        print(f"The two cards are not the same")
    

if __name__ == "__main__":
    main()

