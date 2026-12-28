from pallets import NormalPallet, HazmatPallet
from view import PalletView

class PalletController():
    def __init__(self, data_access):
        self._data_access = data_access

    def workflow(self):
        while True:
            option_selected = input(" -----------------------------------------------\n"
                                    "|     Enter number to select workflow:          |\n" 
                                    " -----------------------------------------------\n"
                                    "           |1| Receive       |\n"
                                    "           |2| List          |\n"
                                    "           |3| Find          |\n"
                                    "           |4| Change        |\n"
                                    "           |5| Delete        |\n"
                                    "           |6| Quit Workflow |\n"
                                    "            -----------------\n"
                                    )
            if option_selected.isdigit() == False or int(option_selected) not in range(7):
                print("Enter a valid menu option")

            elif option_selected == "1":
                pallet_id = input("ID: ")
                pallet_type = input("Normal or Hazmat (N/H): ")
                weight = int(input("Weight: "))
                if pallet_type == "N":
                    try:
                        pallet = NormalPallet(pallet_id, weight)
                        self._data_access.receive(pallet)
                        PalletView.display_msg("Pallet has been put away in inventory")
                    except ValueError:
                        PalletView.display_msg("Weight cannot be negative")
                elif pallet_type == "H":
                    hazard_type = input("Hazard type: ")
                    pallet = HazmatPallet(pallet_id, weight, hazard_type)
                    self._data_access.receive(pallet)
                    PalletView.display_msg("Pallet has been put away in inventory")
                else:
                    PalletView.display_msg("Select either normal or hazmat")

            elif option_selected == "2":
                if self._data_access.list_all() == False:
                    PalletView.display_msg("There are no pallets in inventory")
                else:
                    PalletView.all_inventory_msg(self._data_access.list_all())

            elif option_selected == "3":
                pallet = self._data_access.find(input("Enter pallet ID to query: "))
                if pallet != False:
                    PalletView.found_pallet_msg(pallet)
                else:
                    PalletView.display_msg("Pallet ID does not exist")

            elif option_selected == "4":
                pallet = self._data_access.find(input("Enter pallet ID to change its weight: "))
                if pallet == False:
                    PalletView.display_msg("Pallet ID does not exist")
                else:
                    try:
                        pallet.set_weight(int(input("Enter new weight: ")))
                        PalletView.display_msg("Weight has been changed")
                    except ValueError:
                        PalletView.display_msg("Weight cannot be negative")

            elif option_selected == "5":
                PalletView.deleted_msg(self._data_access.delete(input("Enter pallet ID to delete from inventory: ")))

            elif option_selected == "6":
                return False
            
            
                
                
