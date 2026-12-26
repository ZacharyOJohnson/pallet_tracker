from pallets import NormalPallet, HazmatPallet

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
                pass
            elif option_selected == "2":
                pass
            elif option_selected == "3":
                pass
            elif option_selected == "4":
                pass
            elif option_selected == "5":
                pass
            elif option_selected == "6":
                return False
            
            
                
                
