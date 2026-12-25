from pallets import NormalPallet, HazmatPallet

class PalletController:
    def __init__(self):
        pass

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
            elif option_selected == "6":
                return False
            
            
                
                


pc = PalletController()
pc.workflow()