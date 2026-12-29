from abc import ABC, abstractmethod

class PalletDAO(ABC):
    @abstractmethod
    def receive(self, pallet):
        pass

    @abstractmethod
    def find(self, pallet_id):
        pass

    @abstractmethod
    def list_all(self):
        pass

    @abstractmethod
    def delete(self, pallet_id):
        pass

class MemoryPalletDAO(PalletDAO):
    def __init__(self):
        self._pallet_dict = {}

    def receive(self, pallet):
        if pallet.pallet_id in self._pallet_dict:
            raise DuplicatePalletID
        else:
            self._pallet_dict.setdefault(pallet.pallet_id, pallet)
        
    def find(self, pallet_id):
        pallet = self._pallet_dict.get(pallet_id, False)
        return pallet

    def list_all(self):
        if len(self._pallet_dict) == 0:
            return False
        else:
            pallet_list = []
            for pallet in self._pallet_dict.values():
                pallet_list.append(pallet)
            return pallet_list

    def delete(self, pallet_id):
        deleted_pallet = self._pallet_dict.pop(pallet_id, False)
        return deleted_pallet

class DuplicatePalletID(Exception):
    pass