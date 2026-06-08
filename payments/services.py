from django.db import transaction

from customers.models import Customer
from suppliers.models import Supplier

from customers.services import (
    create_customer_ledger_entry,
)

from suppliers.services import (
    create_supplier_ledger_entry,
)

from .models import (
    CustomerPayment,
    SupplierPayment,
)


@transaction.atomic
def create_customer_payment(
    *,
    customer,
    payment_date,
    amount,
    payment_method,
    reference="",
    notes="",
    user,
):

    customer = Customer.objects.get(
        id=customer
    )

    last_payment = (
        CustomerPayment.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_payment.id + 1
        if last_payment
        else 1
    )

    payment_no = (
        f"CP-{next_id:06d}"
    )

    payment = CustomerPayment.objects.create(
        payment_no=payment_no,

        customer=customer,

        payment_date=payment_date,

        amount=amount,

        payment_method=payment_method,

        reference=reference,

        notes=notes,

        created_by=user,
    )

    create_customer_ledger_entry(
        customer=customer,

        entry_type="payment",

        credit=amount,

        reference_type="customer_payment",

        reference_id=payment.id,

        remarks=(
            f"Customer Payment "
            f"{payment.payment_no}"
        ),
    )

    return payment


@transaction.atomic
def create_supplier_payment(
    *,
    supplier,
    payment_date,
    amount,
    payment_method,
    reference="",
    notes="",
    user,
):

    supplier = Supplier.objects.get(
        id=supplier
    )

    last_payment = (
        SupplierPayment.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_payment.id + 1
        if last_payment
        else 1
    )

    payment_no = (
        f"SP-{next_id:06d}"
    )

    payment = SupplierPayment.objects.create(
        payment_no=payment_no,

        supplier=supplier,

        payment_date=payment_date,

        amount=amount,

        payment_method=payment_method,

        reference=reference,

        notes=notes,

        created_by=user,
    )

    create_supplier_ledger_entry(
        supplier=supplier,

        entry_type="payment",

        credit=amount,

        reference_type="supplier_payment",

        reference_id=payment.id,

        remarks=(
            f"Supplier Payment "
            f"{payment.payment_no}"
        ),
    )

    return payment