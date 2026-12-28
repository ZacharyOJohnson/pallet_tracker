class PalletView():
    def display_msg(text):
        print(text)

    def all_inventory_msg(self):
        for id in self.values():
            if id.is_overweight():
                print(id.__str__() + ", OVERWEIGHT")
            else:
                print(id.__str__())

    def found_pallet_msg(pallet):
        if pallet.is_overweight():
            print(pallet.__str__() + ", OVERWEIGHT")
        else:
            print(pallet.__str__())

    def deleted_msg(deleted_pallet):
        if deleted_pallet == False:
            PalletView.display_msg("Pallet ID does not exist")
        else:
            print(f"{deleted_pallet.__str__()}\nThis pallet has been deleted from inventory")    