from pallets import NormalPallet, HazmatPallet
from view import PalletView
from dao import DuplicatePalletID

class PalletController():
    def __init__(self, data_access):
        self._data_access = data_access

    def workflow(self):
        while True:
            option_selected = input(" --------------------------------------------\n"
                                    f"|              {PalletView.RED}{PalletView.BOLD}PALLET TRACKER{PalletView.RESET}                |\n"
                                    f"|      {PalletView.BLUE}{PalletView.BOLD}Enter number to select workflow:{PalletView.RESET}      |\n" 
                                    " --------------------------------------------\n"
                                    f"           |1| {PalletView.BLUE}Receive{PalletView.RESET}       |\n"
                                    f"           |2| {PalletView.BLUE}List{PalletView.RESET}          |\n"
                                    f"           |3| {PalletView.BLUE}Find{PalletView.RESET}          |\n"
                                    f"           |4| {PalletView.BLUE}Change{PalletView.RESET}        |\n"
                                    f"           |5| {PalletView.BLUE}Delete{PalletView.RESET}        |\n"
                                    f"           |6| {PalletView.RED}Quit Workflow{PalletView.RESET} |\n"
                                    "            -----------------\n"
                                    )
            if option_selected.isdigit() == False or int(option_selected) not in range(1, 7):
                PalletView.display_msg("Enter a valid menu option")

            elif option_selected == "1":
                pallet_id = input("ID: ")
                pallet_type = input("Normal or Hazmat (N/H): ")
                weight = input("Weight: ")
                if pallet_type == "N":
                    try:
                        pallet = NormalPallet(pallet_id, weight)
                        self._data_access.receive(pallet)
                        PalletView.display_msg("Pallet has been put away in inventory")
                    except ValueError:
                        PalletView.display_msg("Weight must be a positive whole number")
                    except DuplicatePalletID:
                        PalletView.display_msg("Pallet ID already exists in inventory\n Enter a valid ID")

                elif pallet_type == "H":
                    try:
                        hazard_type = input(f"{", ".join(HazmatPallet.HAZ_TYPES)}\nHazard type (choose from above list): ")
                        pallet = HazmatPallet(pallet_id, weight, hazard_type)
                        self._data_access.receive(pallet)
                        PalletView.display_msg("Pallet has been put away in inventory")
                    except ValueError:
                        if hazard_type not in HazmatPallet.HAZ_TYPES:
                            PalletView.display_msg("Enter a valid hazard type")
                        else:
                            PalletView.display_msg("Weight must be a positive whole number")
                    except DuplicatePalletID:
                        PalletView.display_msg("Pallet ID already exists in inventory\n Enter a valid ID")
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
                        pallet.set_weight(input("Enter new weight: "))
                        PalletView.display_msg("Weight has been changed")
                    except ValueError:
                        PalletView.display_msg("Weight must be a positive whole number")

            elif option_selected == "5":
                PalletView.deleted_msg(self._data_access.delete(input("Enter pallet ID to delete from inventory: ")))

            elif option_selected == "6":
                return False
            
            
                
                
