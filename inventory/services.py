from django.db import transaction

from rest_framework.exceptions import ValidationError

from .models import (
    Stock,
    StockTransaction,
)


@transaction.atomic
def increase_stock(
    *,
    warehouse,
    variant,
    quantity,
    transaction_type,
    user=None,
    reference_type="",
    reference_id=None,
    note=""
):
    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero"
        )

    stock, created = Stock.objects.get_or_create(
        warehouse=warehouse,
        variant=variant,
        defaults={"quantity": 0},
    )

    if not created:
        stock = Stock.objects.select_for_update().get(
            pk=stock.pk
        )

    before_qty = stock.quantity

    stock.quantity += quantity
    stock.save()

    after_qty = stock.quantity

    StockTransaction.objects.create(
        warehouse=warehouse,
        variant=variant,
        transaction_type=transaction_type,
        quantity=quantity,
        before_qty=before_qty,
        after_qty=after_qty,
        reference_type=reference_type,
        reference_id=reference_id,
        note=note,
        created_by=user,
    )

    return stock


@transaction.atomic
def decrease_stock(
    *,
    warehouse,
    variant,
    quantity,
    transaction_type,
    user=None,
    reference_type="",
    reference_id=None,
    note=""
):
    if quantity <= 0:
        raise ValidationError(
            "Quantity must be greater than zero"
        )

    try:
        # Attempt to lock and retrieve the stock record
        stock = Stock.objects.select_for_update().get(
            warehouse=warehouse,
            variant=variant,
        )
    except Stock.DoesNotExist:
        # If the row doesn't exist, it means the variant was never stocked here
        raise ValidationError(
            {
                "stock": (
                    f"Available: 0, Requested: {quantity}. "
                    "This item has never been stocked in this warehouse."
                )
            }
        )

    if stock.quantity < quantity:
        raise ValidationError(
            {
                "stock": (
                    f"Available: {stock.quantity}, "
                    f"Requested: {quantity}"
                )
            }
        )

    before_qty = stock.quantity

    stock.quantity -= quantity
    stock.save()

    after_qty = stock.quantity

    StockTransaction.objects.create(
        warehouse=warehouse,
        variant=variant,
        transaction_type=transaction_type,
        quantity=quantity,
        before_qty=before_qty,
        after_qty=after_qty,
        reference_type=reference_type,
        reference_id=reference_id,
        note=note,
        created_by=user,
    )

    return stock