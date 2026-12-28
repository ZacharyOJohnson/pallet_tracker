class PalletView():
    def received_msg():
        print("Pallet has been put away in inventory")

    def no_inventory_msg():
        print("There are no pallets in inventory")

    def all_inventory_msg(self):
        for id in self.values():
            if id.is_overweight():
                print(id.__str__() + ", OVERWEIGHT")
            else:
                print(id.__str__())

    def found_pallet_msg(pallet_id):
        if pallet_id.is_overweight():
            print(pallet_id.__str__() + ", OVERWEIGHT")
        else:
            print(pallet_id.__str__())

    def not_found_msg():
        print("Pallet ID does not exist")

    def deleted_msg(deleted_pallet):
        if deleted_pallet == False:
            PalletView.not_found_msg()
        else:
            print(f"{deleted_pallet.__str__()}\nThis pallet has been deleted from inventory")    

    def changed_msg():
        print("Weight changed")