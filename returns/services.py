from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from rest_framework.exceptions import ValidationError

from customers.models import Customer
from suppliers.models import Supplier
from inventory.models import Warehouse
from products.models import ProductVariant

from inventory.services import (
    increase_stock,
    decrease_stock,
)

from customers.services import (
    create_customer_ledger_entry,
)

from suppliers.services import (
    create_supplier_ledger_entry,
)

from .models import (
    Return,
    ReturnItem,
)


@transaction.atomic
def create_return(
    *,
    return_type,
    customer=None,
    supplier=None,
    warehouse=None,
    return_date=None,
    notes="",
    items=None,
    user=None,
):

    last_return = (
        Return.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_return.id + 1
        if last_return
        else 1
    )

    return_no = (
        f"RTN-{next_id:06d}"
    )

    warehouse = Warehouse.objects.get(
        id=warehouse
    )

    subtotal = Decimal("0")

    return_obj = Return.objects.create(
        return_no=return_no,
        return_type=return_type,
        warehouse=warehouse,
        return_date=return_date,
        notes=notes,
        status="draft",
        created_by=user,
    )

    if customer:
        return_obj.customer_id = customer

    if supplier:
        return_obj.supplier_id = supplier

    return_obj.save()

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        total_price = (
            item["quantity"]
            * item["unit_price"]
        )

        subtotal += total_price

        ReturnItem.objects.create(
            return_obj=return_obj,
            variant=variant,
            quantity=item["quantity"],
            unit_price=item["unit_price"],
            total_price=total_price,
            reason=item.get(
                "reason",
                ""
            ),
        )

    return_obj.subtotal = subtotal
    return_obj.save(
        update_fields=["subtotal"]
    )

    return return_obj

@transaction.atomic
def confirm_return(
    *,
    return_obj,
    user,
):

    if return_obj.status != "draft":
        raise ValidationError(
            "Only draft return can be confirmed"
        )

    if (
        return_obj.return_type
        == "customer"
    ):

        for item in return_obj.items.all():

            increase_stock(
                warehouse=return_obj.warehouse,
                variant=item.variant,
                quantity=item.quantity,
                transaction_type="customer_return",
                user=user,
                reference_type="return",
                reference_id=return_obj.id,
            )

        create_customer_ledger_entry(
            customer=return_obj.customer,
            entry_type="return",
            credit=return_obj.subtotal,
            reference_type="return",
            reference_id=return_obj.id,
            remarks=(
                f"Customer Return "
                f"{return_obj.return_no}"
            ),
        )

    else:

        for item in return_obj.items.all():

            decrease_stock(
                warehouse=return_obj.warehouse,
                variant=item.variant,
                quantity=item.quantity,
                transaction_type="supplier_return",
                user=user,
                reference_type="return",
                reference_id=return_obj.id,
            )

        create_supplier_ledger_entry(
            supplier=return_obj.supplier,
            entry_type="return",
            credit=return_obj.subtotal,
            reference_type="return",
            reference_id=return_obj.id,
            remarks=(
                f"Supplier Return "
                f"{return_obj.return_no}"
            ),
        )

    return_obj.status = "confirmed"

    return_obj.confirmed_at = timezone.now()

    return_obj.save(
        update_fields=[
            "status",
            "confirmed_at",
        ]
    )

    return return_obj

@transaction.atomic
def delete_return(
    *,
    return_obj,
):

    if return_obj.status != "draft":
        raise ValidationError(
            "Only draft return can be deleted"
        )

    return_obj.delete()

    return True