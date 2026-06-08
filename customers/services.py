from decimal import Decimal

from django.db import transaction

from .models import (
    Customer,
    CustomerLedger,
)

@transaction.atomic
def create_customer_ledger_entry(
    *,
    customer,
    entry_type,
    debit=Decimal("0"),
    credit=Decimal("0"),
    reference_type="",
    reference_id=None,
    remarks="",
):
    current_balance = customer.current_balance
    new_balance = (
        current_balance
        + debit
        - credit
    )
    ledger = CustomerLedger.objects.create(
        customer=customer,
        entry_type=entry_type,

        debit=debit,
        credit=credit,

        balance_after=new_balance,

        reference_type=reference_type,
        reference_id=reference_id,

        remarks=remarks,
    )

    customer.current_balance = new_balance
    customer.save(
        update_fields=["current_balance"]
    )

    return ledger