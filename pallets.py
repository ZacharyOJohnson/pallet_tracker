from abc import ABC, abstractmethod

class Pallet(ABC):
    def __init__(self, pallet_id, weight):
        self.pallet_id = pallet_id
        self.set_weight(weight)

    def get_weight(self):
        return self._weight

    def set_weight(self, weight):
        if not weight.isdigit() or int(weight) < 0:
            raise ValueError("Weight must be a positive whole number")
        self._weight = int(weight)

    def is_overweight(self):
        return self._weight > self.max_weight()
        
    def __str__(self):
        return f"ID:{self.pallet_id}, {self.get_weight()}lb,"

    @abstractmethod
    def max_weight(self):
        pass

class NormalPallet(Pallet):
    MAX_WEIGHT = 2500

    def __str__(self):
        return super().__str__() + " Normal"

    def max_weight(self):
        return self.MAX_WEIGHT
  
class HazmatPallet(Pallet):
    MAX_WEIGHT = 1500
    HAZ_TYPES = ("Flammable", "Corrosive", "Oxidizer", "Combustible", "Poison")

    def __init__(self, pallet_id, weight, hazard_type):
        super().__init__(pallet_id, weight)
        self.hazard_type = hazard_type
        self.set_hazard_type(hazard_type)

    def get_hazard_type(self):
        return self._hazard_type

    def set_hazard_type(self, hazard_type):
        if hazard_type not in self.HAZ_TYPES:
            raise ValueError("Enter a valid hazard type")
        self._hazard_type = hazard_type
    
    def __str__(self):
        return super().__str__() + f" Hazmat ({self.get_hazard_type()})"

    def max_weight(self):
        return self.MAX_WEIGHT