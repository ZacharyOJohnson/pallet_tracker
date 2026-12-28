from dao import MemoryPalletDAO
from controller import PalletController

def main():
    PalletController(MemoryPalletDAO()).workflow()
    
if __name__ == "__main__":
    main()  