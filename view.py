class PalletView():
    RED = "\033[31m"
    GREEN = "\033[32m"
    BLUE = "\033[94m"
    GOLD = "\033[38;2;204;153;0m" 
    BOLD = "\033[1m"
    ITALIC = "\033[3m"
    RESET = "\033[0m"

    def display_msg(text):
        print(f"{PalletView.BLUE} {PalletView.BOLD}{PalletView.ITALIC}{text}{PalletView.RESET}")

    def all_inventory_msg(self):
        for id in self.values():
            if id.is_overweight():
                print(id.__str__() + f", {PalletView.GOLD}{PalletView.BOLD}OVERWEIGHT{PalletView.RESET}")
            else:
                print(id.__str__())

    def found_pallet_msg(pallet):
        if pallet.is_overweight():
            print(pallet.__str__() + f", {PalletView.GOLD}{PalletView.BOLD}OVERWEIGHT{PalletView.RESET}")
        else:
            print(pallet.__str__())

    def deleted_msg(deleted_pallet):
        if deleted_pallet == False:
            PalletView.display_msg("Pallet ID does not exist")
        else:
            print(deleted_pallet)
            PalletView.display_msg("This pallet has been deleted from inventory")
