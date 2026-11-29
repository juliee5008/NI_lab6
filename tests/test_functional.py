import pytest

from src.manager import Manager
from src.models import Parameters, Transfer

def test_total_pln_accuracy():
    manager = Manager(Parameters())

    apartment_costs = manager.get_apartment_costs('apart-polanka',2025, 1)
    apartment_sett = manager.get_settlement('apart-polanka',2025,1)
    tenants_sett = manager.create_tenants_settlements(apartment_sett)


    total_tenants_due = 0
    for tenant in tenants_sett:
        total_tenants_due += tenant.total_due_pln
    
    assert total_tenants_due == apartment_costs

    del manager.tenants['tenant-3']
    apartment_sett = manager.get_settlement('apart-polanka',2025,1)
    tenants_sett = manager.create_tenants_settlements(apartment_sett)
    total_tenants_due = 0

    for tenant in tenants_sett:
        total_tenants_due += tenant.total_due_pln
    
    assert total_tenants_due == apartment_costs

def test_debtors():
    manager = Manager(Parameters())

    # brak dłużników
    debtors = manager.get_debtors('apart-polanka', 1, 2025)
    assert len(debtors) == 0

    #Kowalski niedopłata
    manager.transfers.append(Transfer(amount_pln=1300.0, date='2025-02-02', settlement_year=2025, settlement_month=2, tenant='tenant-2'))

    #Nowak placi w dwóch ratach pełną kwotę
    manager.transfers.append(Transfer(amount_pln=1000.0, date='2025-02-02', settlement_year=2025, settlement_month=2, tenant='tenant-1'))
    manager.transfers.append(Transfer(amount_pln=500.0, date='2025-02-03', settlement_year=2025, settlement_month=2, tenant='tenant-1'))

    #brak wplaty dla E. Adamskiej

    debtors = manager.get_debtors('apart-polanka', 2, 2025)
    names = [tenant.name for tenant in debtors]
    assert len(debtors) == 2
    assert "Jan Nowak" not in names
    assert "Ewa Adamska" in names
    assert "Adam Kowalski" in names
