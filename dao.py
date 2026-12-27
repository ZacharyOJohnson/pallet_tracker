from abc import ABC, abstractmethod

class PalletDAO(ABC):
    pallets = {}

    @abstractmethod
    def receive(pallets, pallet):
        pass

    @abstractmethod
    def find(pallet_id):
        pass

    @abstractmethod
    def list_all():
        pass

    @abstractmethod
    def delete(pallet_id):
        pass

class MemoryPalletDAO(PalletDAO):
    def receive(pallet_id, pallet):
        PalletDAO.pallets.setdefault(pallet.pallet_id, pallet)
        
    def find(self, pallet_id):
        pallet = PalletDAO.pallets.get(pallet_id, False)
        return pallet

    def list_all(self):
        if len(PalletDAO.pallets) == 0:
            return False
        else:
            return PalletDAO.pallets

    def delete(self, pallet_id):
        deleted_pallet = PalletDAO.pallets.pop(pallet_id, "Pallet ID does not exist")
        return deleted_pallet