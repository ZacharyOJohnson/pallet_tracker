from abc import ABC, abstractmethod

class PalletDAO(ABC):
    pallets = {}

    @abstractmethod
    def receive(pallet, pallets):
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
    def receive(pallet):
        pass

    def find(pallet_id):
        pass

    def list_all():
        pass

    def delete(pallet_id):
        pass