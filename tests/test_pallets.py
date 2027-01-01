from pallets import NormalPallet, HazmatPallet
import pytest

class TestOverweight:
    def test_at_max_not_overweight_for_normal_pallet(self):
        pallet = NormalPallet("5QB-1001", "2500")
        assert not pallet.is_overweight()

    def test_overweight_for_normal_pallet(self):
        pallet = NormalPallet("19V-H823", "2501")
        assert pallet.is_overweight()

    def test_at_max_not_overweight_for_hazmat_pallet(self):
        pallet = HazmatPallet("3KX-4555", "1500", "Corrosive")
        assert not pallet.is_overweight()

    def test_overweight_for_hazmat_pallet(self):
        pallet = HazmatPallet("7YE-9900", "1501", "Poison")
        assert pallet.is_overweight()