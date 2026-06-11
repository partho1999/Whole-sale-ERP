from django.db import transaction

from rest_framework.exceptions import ValidationError

from inventory.models import Warehouse
from products.models import ProductVariant

from inventory.services import (
    increase_stock,
    decrease_stock,
)

from .models import (
    StockAdjustment,
    StockAdjustmentItem,
)


@transaction.atomic
def create_adjustment(
    *,
    warehouse,
    adjustment_type,
    notes="",
    items,
    user,
):

    warehouse = Warehouse.objects.get(
        id=warehouse
    )

    last_adjustment = (
        StockAdjustment.objects
        .order_by("-id")
        .first()
    )

    next_id = (
        last_adjustment.id + 1
        if last_adjustment
        else 1
    )

    adjustment_no = (
        f"ADJ-{next_id:06d}"
    )

    adjustment = (
        StockAdjustment.objects.create(
            adjustment_no=adjustment_no,
            warehouse=warehouse,
            adjustment_type=adjustment_type,
            notes=notes,
            status="draft",
            created_by=user,
        )
    )

    for item in items:

        variant = ProductVariant.objects.get(
            id=item["variant"]
        )

        StockAdjustmentItem.objects.create(
            adjustment=adjustment,
            variant=variant,
            quantity=item["quantity"],
            reason=item.get(
                "reason",
                ""
            ),
        )

    return adjustment


@transaction.atomic
def confirm_adjustment(
    *,
    adjustment,
    user,
):

    adjustment = (
        StockAdjustment.objects
        .select_for_update()
        .get(id=adjustment.id)
    )

    if adjustment.status != "draft":
        raise ValidationError(
            "Only draft adjustment can be confirmed."
        )

    for item in adjustment.items.all():

        if adjustment.adjustment_type in [
            "damage",
            "loss",
        ]:

            decrease_stock(
                warehouse=adjustment.warehouse,
                variant=item.variant,
                quantity=item.quantity,
                transaction_type="adjustment",
                user=user,
                reference_type="adjustment",
                reference_id=adjustment.id,
                note=item.reason,
            )

        elif adjustment.adjustment_type == "found":

            increase_stock(
                warehouse=adjustment.warehouse,
                variant=item.variant,
                quantity=item.quantity,
                transaction_type="adjustment",
                user=user,
                reference_type="adjustment",
                reference_id=adjustment.id,
                note=item.reason,
            )

    adjustment.status = "confirmed"

    adjustment.save(
        update_fields=["status"]
    )

    return adjustment


@transaction.atomic
def delete_adjustment(
    *,
    adjustment,
):

    if adjustment.status != "draft":
        raise ValidationError(
            "Only draft adjustment can be deleted."
        )

    adjustment.delete()

    return True