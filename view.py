class PalletView():
    def received_msg():
        print("Pallet has been put away in inventory")

    def no_inventory_msg():
        print("There are no pallets in inventory")

    def all_inventory_msg(self):
        for id in self.values():
            print(id.__str__())

    def found_pallet_msg(pallet_id):
        print(pallet_id.__str__())

    def deleted_msg(deleted_pallet):
        print(f"{deleted_pallet.__str__()}\nThis pallet has been deleted from inventory")    

    def changed_msg():
        print("Weight changed")