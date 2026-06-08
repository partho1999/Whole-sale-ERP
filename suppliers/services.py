from decimal import Decimal

from django.db import transaction

from .models import (
    Supplier,
    SupplierLedger,
)

@transaction.atomic
def create_supplier_ledger_entry(
    *,
    supplier,
    entry_type,
    debit=Decimal("0"),
    credit=Decimal("0"),
    reference_type="",
    reference_id=None,
    remarks="",
):
    current_balance = supplier.current_balance
    new_balance = (
        current_balance
        + debit
        - credit
    )

    ledger = SupplierLedger.objects.create(
        supplier=supplier,
        entry_type=entry_type,

        debit=debit,
        credit=credit,

        balance_after=new_balance,

        reference_type=reference_type,
        reference_id=reference_id,

        remarks=remarks,
    )

    supplier.current_balance = new_balance

    supplier.save(
        update_fields=["current_balance"]
    )

    return ledger